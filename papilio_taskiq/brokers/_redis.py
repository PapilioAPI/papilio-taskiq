from collections.abc import Callable, Generator, Iterable, Mapping
from dataclasses import dataclass, field
from types import FunctionType
from typing import TypeVar, Unpack, cast, overload

from taskiq import AsyncBroker

from .._tools.registration import (
    copy_task_function,
    registration_name,
    registration_options,
)
from ..options import TaskOptions
from ..schedulers._inline import store_inline_schedules
from ..schedulers.triggers import Cron, Interval

_Task = TypeVar("_Task", bound=Callable[..., object])


@dataclass(frozen=True, slots=True)
class Route:
    handler: Callable[..., object]
    name: str
    queue: str
    schedule: Cron | Interval | None
    labels: Mapping[str, object]


@dataclass(frozen=True, slots=True)
class Declaration:
    handler: Callable[..., object]
    queue: str | None
    options: TaskOptions


@dataclass(frozen=True, slots=True, eq=False)
class RedisRouter:
    """Collect a feature's task functions and default Redis destination."""

    queue: str | None = None
    _tasks: list[Declaration] = field(
        default_factory=list[Declaration], init=False, repr=False
    )

    @property
    def tasks(self) -> tuple[tuple[Callable[..., object], str | None], ...]:
        """Return a snapshot of the feature's declarations."""
        return tuple((task.handler, task.queue) for task in self._tasks)

    @property
    def declarations(self) -> tuple[Declaration, ...]:
        return tuple(self._tasks)

    @overload
    def task(
        self,
        handler: _Task,
        /,
        *,
        queue: str | None = None,
        **options: Unpack[TaskOptions],
    ) -> _Task: ...

    @overload
    def task(
        self, /, *, queue: str | None = None, **options: Unpack[TaskOptions]
    ) -> Callable[[_Task], _Task]: ...

    def task(
        self,
        handler: _Task | None = None,
        /,
        *,
        queue: str | None = None,
        **options: Unpack[TaskOptions],
    ) -> _Task | Callable[[_Task], _Task]:
        """Declare a task with an optional queue, name, schedule and native labels."""

        def declare(function: _Task) -> _Task:
            handler = function
            if not isinstance(handler, FunctionType):
                raise TypeError(
                    f"{type(self).__name__} requires Python task functions."
                )
            declaration = Declaration(handler, queue, options)
            self._tasks.append(declaration)
            return function

        if handler is None:
            return declare
        return declare(handler)


def routes(
    router: RedisRouter, default: str, named: Callable[[str], str]
) -> Generator[Route, None, None]:
    """Resolve declarations directly into RouteTable's atomic registration batch."""
    queue = default if router.queue is None else named(router.queue)
    for declaration in router.declarations:
        name = registration_name(declaration.handler, declaration.options)
        override = declaration.queue
        destination = queue if override is None else named(override)
        schedule, labels = registration_options(
            name, declaration.options, route_labels={"queue_name"}
        )
        yield Route(declaration.handler, name, destination, schedule, labels)


def register(broker: AsyncBroker, selected: Iterable[Route], queue: str) -> None:
    """Install tasks on this worker without modifying the original functions."""
    inline: dict[str, Cron | Interval] = {}
    found = False
    for route in selected:
        found = True
        # The router already accepted only Python functions at declaration.
        handler = cast(FunctionType, route.handler)
        task = copy_task_function(handler)
        broker.register_task(
            task, task_name=route.name, queue_name=route.queue, **route.labels
        )
        if route.schedule is not None:
            inline[route.name] = route.schedule
    if not found:
        raise ValueError(f"No tasks are registered for Redis worker {queue!r}.")
    if inline:
        store_inline_schedules(broker, inline)
