# HUSB311 TCPC Driver Topic History

> Topic-local lifecycle, replacements, and background. Full decision records live in `docs/adr/`.

## Lifecycle / Compatibility

- New topic. It owns the contract for the crate's port-controller driver surface.
- The register map follows the standard port-controller interface, so the transport contract is
  not specific to this crate's callers: any port-controller manager can adopt it.

## Replacements / Background

- Derived from the sister crate `fusb302`, which drives an unrelated BMC PHY with a similar
  shape: a typed register map, a typed error, and one driver type that owns its I2C bus.
- The transport contract differs from that sister crate deliberately: the HUSB311 exposes a
  port-controller receive and transmit window with their own byte counts, not a FIFO that is
  written token by token.

## Related Changes

- `./SPEC.md`
- `./IMPLEMENTATION.md`
