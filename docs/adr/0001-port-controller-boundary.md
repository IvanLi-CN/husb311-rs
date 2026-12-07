# ADR 0001: Port-Controller Boundary

## Decision

This crate is a port-controller driver. It owns register access, CC role and
pull configuration, alert handling, status decoding, and message transport. It
does not construct messages, choose contracts, sequence power paths, or decide
roles.

## Consequences

- The driver never waits, retries, or times out on its own. `transmit` queues a
  message and returns; the caller reads the outcome when the transmit alert
  fires. `soft_reset` starts a restart and returns; the caller waits for
  initialization to finish.
- No policy state is stored. Message identifiers, retry budgets, and contract
  tracking stay with the caller.
- A port-controller manager can swap controllers without changing its policy.
