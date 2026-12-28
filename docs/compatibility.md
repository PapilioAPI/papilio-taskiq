# Broker compatibility

Run YDB and Google Cloud Pub/Sub in separate worker environments when using `papilio-celery[gcpubsub]`. The supported YDB driver requires protobuf below 7. The Celery Google Pub/Sub transport currently resolves to Kombu with protobuf 7.36.2. The base packages can share an environment.
