from collections.abc import Sequence
from contextlib import AbstractAsyncContextManager
from dataclasses import dataclass
from typing import TYPE_CHECKING, Protocol

from ... import schedulers
from ..._tools.registration import RouteTable
from .._redis import RedisRouter, Route, register, routes
from ._native import RedisStreamBroker, RedisStreamClusterBroker
from ._producer import RedisStreamProducer, open_producer
from ._sentinel import RedisStreamSentinelBroker

if TYPE_CHECKING:
    from taskiq import ScheduleSource

NativeBroker = RedisStreamBroker | RedisStreamClusterBroker | RedisStreamSentinelBroker


class BrokerFactory(Protocol):
    def __call__(self, *, queue_name: str) -> NativeBroker: ...


def _named_queue(queue: str) -> str:
    if not queue:
        raise ValueError("RedisStreamApp requires a named Redis destination.")
    return queue


@dataclass(frozen=True, slots=True, eq=False)
class RedisStreamRouter(RedisRouter):
    """Collect tasks for the Redis stream transport."""


class RedisStreamApp:
    """Compose Taskiq workers for this Redis transport."""

    def __init__(
        self,
        url: str | None = None,
        *,
        queue: str,
        consumer_id: str = "0",
        broker_factory: BrokerFactory | None = None,
    ) -> None:
        factory = broker_factory
        if factory is None:
            if url is None:
                raise ValueError("Provide a Redis URL or a stream broker factory.")
            factory = _stream_factory(url, consumer_id)
        self._queue = _named_queue(queue)
        self._broker_factory = factory
        self._routes = RouteTable[Route]()

    def include_router(self, router: RedisStreamRouter) -> None:
        """Resolve task, router and application defaults in that order."""
        declared = routes(router, self._queue, _named_queue)
        self._routes.include(declared)

    def create_broker(self, *, queue: str | None = None) -> NativeBroker:
        """Create a native worker broker for its configured destination or streams."""
        selected = self._queue if queue is None else _named_queue(queue)
        broker = self._broker_factory(queue_name=selected)
        if broker.queue_name != selected:
            raise ValueError(
                f"Redis worker factory must configure {selected!r} as its queue."
            )
        queues = _worker_streams(broker, selected)
        matching = (
            route for route in self._routes.by_name.values() if route.queue in queues
        )
        register(broker, matching, selected)
        return broker

    def create_scheduler(
        self,
        *,
        queue: str | None = None,
        sources: Sequence["ScheduleSource"] = (),
        labels: bool = False,
    ) -> schedulers.Scheduler:
        """Create a Taskiq scheduler for the selected destinations."""
        broker = self.create_broker(queue=queue)
        return schedulers.Scheduler(broker, sources=sources, labels=labels)

    def producer(self) -> AbstractAsyncContextManager[RedisStreamProducer]:
        """Start one native broker for use throughout the sending process lifespan."""

        routes = self._routes.by_name.copy()

        def factory() -> NativeBroker:
            return self._broker_factory(queue_name=self._queue)

        return open_producer(factory, routes)


def _worker_streams(broker: NativeBroker, queue: str) -> set[str]:
    queues = {queue, *broker.additional_streams}
    if isinstance(broker, RedisStreamClusterBroker):
        slots = {broker.redis.keyslot(name) for name in queues}
        if len(slots) > 1:
            raise ValueError("Redis Cluster worker streams must share a hash slot.")
    return queues


def _stream_factory(url: str, consumer_id: str) -> BrokerFactory:
    def create(*, queue_name: str) -> RedisStreamBroker:
        return RedisStreamBroker(url, queue_name=queue_name, consumer_id=consumer_id)

    return create
