# Papilio Taskiq architecture

Publish work, run workers, schedule recurring tasks and read results with Taskiq brokers.

## Usage boundary

Define a schedule, then choose a broker and result backend. A worker executes tasks and the scheduler submits due runs.

## Package boundary

The repository builds `papilio_taskiq` from the directory of the same name at the repository root. Start at [the public API](papilio_taskiq/__init__.py).

The package groups its public code under `brokers`, `cli`, `middlewares`, `options.py`, `results`, `schedulers`.

## Family dependencies

```mermaid
graph LR
    papilio-taskiq --> papilio-cli

```

## Import migration

This project owns the `taskiq` functionality extracted from `papilio-tasks`. Import it through `papilio_taskiq`. [See usage](docs/README.md).

## Registration and dispatch

The three Redis transports share route resolution and registration. Each transport constructs its own native broker. A worker dependency is excluded from the sender signature at registration. Calls that fill every positional slot in a positional signature need only an argument count check. Defaults, keyword arguments and variadic signatures still use Python signature binding.
