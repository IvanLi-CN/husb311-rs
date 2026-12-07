# ADR 0003: Standard Registers Only

## Decision

The driver reads and writes the standard port-controller interface registers
and nothing else, with one exception: the vendor-block soft reset at `0xA0`.
Registers the driver does not configure are still named in the register map.

Read-only capability registers, the power and fault action controls, and
fault-status interrupt masking are out of scope. The vendor documentation
summarises those tables in a form that does not reproduce the individual bit
positions, and this crate does not guess at them.

## Consequences

- A caller that needs a capability register or an action control must extend
  this crate deliberately, with the vendor documentation in hand.
- The crate cannot be misused to write the undocumented vendor area: there is
  no API that reaches it.
- The register map stays honest about what this driver does and does not
  configure.
