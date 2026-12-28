# Papilio Taskiq guide

Publish work, run workers, schedule recurring tasks and read results with Taskiq brokers.

```python
from papilio_taskiq import Cron

daily = Cron("0 1 * * *")
assert daily.expression == "0 1 * * *"
```

## Guides

- [Broker compatibility](compatibility.md)
- [Taskiq brokers](taskiq/brokers.md)
- [Taskiq CLI](taskiq/cli.md)
- [Dishka in Taskiq workers](taskiq/dishka.md)
- [Kafka broker](taskiq/kafka.md)
- [Taskiq middleware](taskiq/middlewares.md)
- [NATS brokers](taskiq/nats.md)
- [PostgreSQL broker](taskiq/postgresql.md)
- [Run modular Taskiq jobs](taskiq/quickstart.md)
- [RabbitMQ producer with Dishka](taskiq/rabbit-dishka.md)
- [Redis brokers](taskiq/redis.md)
- [Taskiq result backends](taskiq/results.md)
- [Taskiq schedulers](taskiq/schedulers.md)
- [Azure Service Bus broker](taskiq/service-bus.md)
- [Amazon SQS brokers](taskiq/sqs.md)
- [Troubleshoot Taskiq jobs](taskiq/troubleshooting.md)
- [YDB broker](taskiq/ydb.md)
- [ZeroMQ broker](taskiq/zmq.md)

## Optional dependencies

- `zmq` — `taskiq[zmq]>=0.13,<0.14`
- `rabbit` — `taskiq-aio-pika>=0.6.1,<0.7`
- `dishka` — `dishka>=1.10.1,<2`
- `rabbit-dishka` — `papilio-taskiq[rabbit,dishka]`
- `redis` — `taskiq-redis>=1.2.4,<2`
- `nats` — `taskiq-nats>=0.7,<0.8`, `nats-py>=2.9,<3`
- `kafka` — `taskiq-aio-kafka>=1,<2`
- `sqs` — `taskiq-sqs>=0.1,<0.2`
- `aio-sqs` — `taskiq-aio-sqs>=2.1.1,<3`
- `postgresql` — `taskiq-postgresql[asyncpg]>=0.5,<0.6`
- `postgres-schedule` — `taskiq-postgres[asyncpg]>=0.11,<0.12`
- `ydb` — `taskiq-ydb>=0.4,<0.5`, `ydb>=3.37,<4`
- `service-bus` — `taskiq-service-bus>=0.3,<0.4`, `azure-servicebus>=7.14.3,<8`
- `all` — `papilio-taskiq[zmq,rabbit,redis,nats,kafka,sqs,aio-sqs,postgresql,postgres-schedule,ydb,service-bus]`

## Commands

- `papilio-taskiq` → `papilio_taskiq.cli._main:main`
- `papilio-tasks` → `papilio_taskiq.cli._main:main`
