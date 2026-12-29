<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <img src="assets/banner-light.svg" width="1120" alt="Papilio Taskiq">
  </picture>
  <h1>Papilio Taskiq</h1>
</div>

[فارسی](README.fa.md) · [Guides](docs/README.md) · [Architecture](ARCHITECTURE.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT](LICENSE)

Publish work, run workers, schedule recurring tasks and read results with Taskiq brokers.

Define a schedule, then choose a broker and result backend. A worker executes tasks and the scheduler submits due runs.

## Install from a checkout

Python >=3.11 · Run from the repository root in a virtual environment.

```sh
python -m pip install "papilio-cli @ git+https://github.com/PapilioAPI/papilio-cli.git@main" .
```

Git installs the related packages from their main branches. Pin each reference to a commit for reproducible builds.

## Example

```python
from papilio_taskiq import Cron

daily = Cron("0 1 * * *")
assert daily.expression == "0 1 * * *"
```

## Optional features

`zmq`, `rabbit`, `dishka`, `rabbit-dishka`, `redis`, `nats`, `kafka`, `sqs`, `aio-sqs`, `postgresql`, `postgres-schedule`, `ydb`, `service-bus`, `all`

Example installation

```sh
python -m pip install "papilio-cli @ git+https://github.com/PapilioAPI/papilio-cli.git@main" ".[zmq]"
```

## Related packages

[`papilio-celery`](https://github.com/PapilioAPI/papilio-celery) · [`papilio-faststream`](https://github.com/PapilioAPI/papilio-faststream) · [`papilio-redis`](https://github.com/PapilioAPI/papilio-redis) · [All Papilio packages](https://github.com/PapilioAPI/papilio#explore-the-ecosystem)

[Usage and configuration](docs/README.md) · [GitHub Issues](https://github.com/PapilioAPI/papilio-taskiq/issues)
