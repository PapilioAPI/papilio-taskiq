try:
    from aiokafka.coordinator.assignors.roundrobin import (  # pyright: ignore[reportMissingTypeStubs]
        RoundRobinPartitionAssignor,
    )
    from aiokafka.partitioner import (  # pyright: ignore[reportMissingTypeStubs]
        DefaultPartitioner,
    )
    from kafka.admin import KafkaAdminClient, NewTopic
    from kafka.errors import TopicAlreadyExistsError
    from taskiq import AsyncBroker, AsyncResultBackend
    from taskiq_aio_kafka import (  # pyright: ignore[reportMissingTypeStubs]
        AioKafkaBroker,
    )
    from taskiq_aio_kafka.constants import (  # pyright: ignore[reportMissingTypeStubs]
        TASK_TOPIC_LABEL,
    )
    from taskiq_aio_kafka.kicker import (  # pyright: ignore[reportMissingTypeStubs]
        AioKafkaKicker,
    )
    from taskiq_aio_kafka.topic import (  # pyright: ignore[reportMissingTypeStubs]
        Topic,
        TopicConfig,
    )
except ModuleNotFoundError as error:
    if error.name not in {"aiokafka", "kafka", "taskiq", "taskiq_aio_kafka"}:
        raise
    raise ModuleNotFoundError(
        "The Kafka broker requires the Taskiq Kafka adapter. "
        "Install papilio-taskiq[kafka].",
        name=error.name,
    ) from error

__all__ = [
    "TASK_TOPIC_LABEL",
    "AioKafkaBroker",
    "AioKafkaKicker",
    "AsyncBroker",
    "AsyncResultBackend",
    "DefaultPartitioner",
    "KafkaAdminClient",
    "NewTopic",
    "RoundRobinPartitionAssignor",
    "Topic",
    "TopicAlreadyExistsError",
    "TopicConfig",
]
