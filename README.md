<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="540" alt="Papilio Taskiq">
  </picture>
  <h1>Papilio Taskiq</h1>
  <p dir="ltr">
    <a href="https://github.com/PapilioAPI/papilio-taskiq/blob/main/CHANGELOG.md"><img alt="Repository version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-2458B8"></a>
    <a href="https://pypi.org/project/papilio-taskiq/"><img alt="PyPI" src="https://img.shields.io/pypi/v/papilio-taskiq?color=2458B8"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-taskiq/"><img alt="Python 3.11+" src="https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/PapilioAPI/papilio-taskiq/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/PapilioAPI/papilio-taskiq/tree/main/docs">Documentation</a> ·
    <a href="https://github.com/PapilioAPI/papilio-taskiq/releases">Releases</a> ·
    <a href="https://github.com/PapilioAPI/papilio-taskiq/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/PapilioAPI/papilio-taskiq/blob/main/CONTRIBUTING.md">Contributing</a> ·
    <a href="https://github.com/PapilioAPI/papilio-taskiq/issues">Issues</a> ·
    <a href="https://github.com/PapilioAPI/papilio-taskiq/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Publish work, run workers, schedule recurring tasks and read results with Taskiq brokers.

Define a schedule, then choose a broker and result backend. A worker executes tasks and the scheduler submits due runs.

## Installation

```sh
python -m pip install papilio-taskiq
```

## Quickstart

Run a task in the same process, enqueue a calculation and read its result. The sample prints 375 without an external broker.

```python
import asyncio

from papilio_taskiq.brokers.memory import InMemoryApp, InMemoryRouter

billing = InMemoryRouter()


@billing.task
async def total_cents(unit_cents: int, quantity: int) -> int:
    return unit_cents * quantity


app = InMemoryApp()
app.include_router(billing)


async def main() -> None:
    async with app.run() as runner:
        task = runner.task(total_cents)
        job = await task.kiq(unit_cents=125, quantity=3)
        result = await job.wait_result(timeout=5)
        print(result.raise_for_error().return_value)


if __name__ == "__main__":
    asyncio.run(main())
```

## Optional features

`zmq`, `rabbit`, `dishka`, `rabbit-dishka`, `redis`, `nats`, `kafka`, `sqs`, `aio-sqs`, `postgresql`, `postgres-schedule`, `ydb`, `service-bus`, `all`

```sh
python -m pip install "papilio-taskiq[zmq]"
```

## Guides

- [Broker compatibility](https://github.com/PapilioAPI/papilio-taskiq/blob/main/docs/compatibility.md)
- [Taskiq brokers](https://github.com/PapilioAPI/papilio-taskiq/blob/main/docs/taskiq/brokers.md)
- [Taskiq CLI](https://github.com/PapilioAPI/papilio-taskiq/blob/main/docs/taskiq/cli.md)
- [Dishka in Taskiq workers](https://github.com/PapilioAPI/papilio-taskiq/blob/main/docs/taskiq/dishka.md)
- [Kafka broker](https://github.com/PapilioAPI/papilio-taskiq/blob/main/docs/taskiq/kafka.md)

## Related packages

[`papilio-celery`](https://github.com/PapilioAPI/papilio-celery) · [`papilio-faststream`](https://github.com/PapilioAPI/papilio-faststream) · [`papilio-redis`](https://github.com/PapilioAPI/papilio-redis) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

## License

This project is distributed under the [MIT License](https://github.com/PapilioAPI/papilio-taskiq/blob/main/LICENSE).

---

[Architecture](https://github.com/PapilioAPI/papilio-taskiq/blob/main/ARCHITECTURE.md) · [Contributing](https://github.com/PapilioAPI/papilio-taskiq/blob/main/CONTRIBUTING.md) · [Security](https://github.com/PapilioAPI/papilio-taskiq/blob/main/SECURITY.md)
