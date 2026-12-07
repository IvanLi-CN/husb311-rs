# ADR 0005: Register Coverage Is Checked Against the Datasheet

## Decision

Every register address, bit position, encoding, and transport rule this crate implements is
checked against Hynetek's HUSB311 datasheet, Rev 2.10. Where the datasheet marks a field *not
supported*, the field is not modelled.

## Context

The transport contract, the identity rule, and most of the register map were derived from two
independent HUSB311 implementations before the datasheet's register table was read end to end.
Reading Table 7 line by line changed three things:

- `ROLE_CONTROL` encodes `00b` as reserved, so a pull value must not encode it.
- `CC_STATUS` reports one two-bit field with a different meaning per role, so a level can only be
  decoded together with the pull this port presents.
- `POWER_CONTROL`, the fault bits above `I2C_ERROR`, four `POWER_STATUS` bits, two of the six
  power-status mask bits, and both voltage alarms are marked not supported.

What survived the audit unchanged: the identity register pair, the alert and mask maps, the four
`COMMAND` values, the message-header field positions including `10b` for Revision 3.0, the
receive-detector bits, the frame-type encodings, the transmit byte-count and retry fields, and the
receive byte-count rule — which counts from the frame-type register, never exceeds 31, and reports
`0x01` for a Cable Reset.

## Consequences

- The datasheet is the authority for every modelled field. An implementation elsewhere is not
  evidence about this part.
- One thing has no datasheet basis: the soft reset at `0xA0`. It is taken from other HUSB311
  implementations, it is the only vendor-block write, and the README says so.
- A datasheet revision that changes a supported marking requires re-running the audit, not just a
  version bump.
