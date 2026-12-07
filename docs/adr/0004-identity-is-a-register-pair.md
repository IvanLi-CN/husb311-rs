# ADR 0004: Identity Is a Register Pair, Never a Nibble

## Decision

Parts are identified by comparing the complete 16-bit vendor and product
registers together. No single byte, and no high nibble of a single byte, is
ever used to name a device.

## Context

The HUSB311 `VENDOR_ID` is `0x2E99`, so its low byte reads `0x99`. The high
nibble of that byte, `0x9`, is also the family encoding of an unrelated Type-C
PHY family. A probe that reads one byte and tests its high nibble therefore
reports a HUSB311 as that other family.

## Consequences

- `Identity::is_husb311` requires both registers to match, and the integration
  tests cover a matching pair, a wrong product identity, and the lone low byte.
- A caller that probes several devices at different addresses must keep the
  same rule at every address: the byte at one offset is not a device identity.
