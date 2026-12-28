from inspect import signature

import pytest

from papilio_taskiq._tools.wire import WireArguments


def test_positional_call_keeps_defaults_and_rejects_worker_arguments() -> None:
    def submit(key: int, /, count: int = 1) -> None: ...

    wire = WireArguments(signature(submit), ("service",))
    wire.validate((1, 2), {})
    wire.validate((1,), {})
    wire.validate((1,), {"count": 2})
    with pytest.raises(TypeError):
        wire.validate((), {})
    with pytest.raises(TypeError):
        wire.validate((1, 2, 3), {})
    with pytest.raises(TypeError):
        wire.validate((1, 2), {"count": 3})
    with pytest.raises(TypeError, match="worker"):
        wire.validate((1,), {"service": 3})


def test_variadic_call_still_requires_keyword_only_parameters() -> None:
    def submit(*items: int, mode: str, **extra: object) -> None: ...

    wire = WireArguments(signature(submit), ("service",))
    wire.validate((1, 2, 3), {"mode": "all", "dry": True})
    with pytest.raises(TypeError):
        wire.validate((1, 2, 3), {})
    with pytest.raises(TypeError, match="worker"):
        wire.validate((), {"service": "client", "mode": "all"})
