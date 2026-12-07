# ADR 0002: Compile-Time Sync and Async Selection

## Decision

One set of driver methods serves both the blocking and the asynchronous I2C
traits. The `async` feature selects which one at compile time, and no runtime
branch or second code path exists.

## Consequences

- The driver holds a single generic `I2C` parameter and no runtime executor.
- The synchronous and asynchronous APIs cannot drift apart, because they are
  the same source.
- Callers that need both must build the crate twice, once per feature.
