# ADR 0003: Standard Registers Only

## Decision

The driver reads and writes the standard port-controller interface registers
and nothing else, with one exception: the vendor-block soft reset at `0xA0`.
Registers the driver does not configure are still named in the register map.

Read-only capability registers, the power and fault action controls, and
fault-status interrupt masking are out of scope, and bit fields the datasheet
marks *not supported* are not modelled at all. `POWER_CONTROL` cannot force or
bleed a discharge on this part, the `FAULT_STATUS` bits above `I2C_ERROR` never
assert, and two of the six maskable power-status changes cannot be raised.

Modelling those fields would hand a caller a state the hardware cannot reach,
and the datasheet gives each one an explicit "Not support" marking, so the
scope limit follows the part rather than a gap in its documentation.

## Consequences

- A caller that needs a capability register or an action control must extend
  this crate deliberately, with the vendor documentation in hand.
- The crate cannot be misused to write the undocumented vendor area: there is
  no API that reaches it.
- The register map stays honest about what this driver does and does not
  configure.
