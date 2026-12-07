# HUSB311 TCPC Driver Contract

> This file defines the long-lived contract. Landing status and verification commands live in
> `IMPLEMENTATION.md`; lifecycle notes live in `HISTORY.md`.

## Context and Scope

- Context: the Hynetek HUSB311 is a USB Type-C Power Delivery port controller. A port-controller
  manager needs a register-level driver that is usable from blocking and asynchronous firmware
  alike, and that cannot reach past the port-controller interface into vendor registers.
- In scope: the register map this driver covers, the identity rule, the receive and transmit
  transport contract, initialization and alert semantics, and what the driver must never do.
- Out of scope: Power Delivery policy, contract selection, power-path control, and the vendor
  register block beyond the soft reset.

## Terms and Interfaces

- `identity`: the three 16-bit registers read as one observation and compared as a whole.
- `transport buffer`: the receive and transmit address windows. The receive window reports its own
  byte count; the transmit window is written as one transaction.
- `frame type`: the Start-of-Packet kind of a frame, including the headerless Hard Reset and Cable
  Reset signalling.
- Interface: `Husb311<I2C>`, constructed with `new` or `with_address`, released with `release`.

## Requirements

### REQ-HUSB311-001

- The driver MUST identify the part from the complete vendor and product register pair, and MUST
  NOT name a device from one byte or one nibble.
- Inputs: the three 16-bit identity registers.
- Outputs: `Identity` plus `Identity::is_husb311`.

### REQ-HUSB311-002

- The driver MUST touch only the standard port-controller register block, except for the
  vendor-block soft reset.
- Inputs: any driver call.
- Outputs: I2C transactions that address only registers named in `Register`.

### REQ-HUSB311-003

- The driver MUST NOT wait, retry, or time out internally.
- Inputs: `transmit`, `soft_reset`.
- Outputs: a returned result, with the outcome left to the caller.

### REQ-HUSB311-004

- Writing the transmit buffer MUST use a single I2C transaction carrying the byte count, the
  message header, and the payload, and MUST start the transfer by writing the frame type in a
  separate call.
- Inputs: a `PdPacket`, a `RetryCount`.
- Outputs: the documented transmit sequence.

### REQ-HUSB311-005

- Reading a received message MUST trust the receive byte count and read exactly that many bytes.
- Inputs: the receive byte-count register.
- Outputs: an optional `PdPacket`, or a typed receive error for a count that cannot hold a header,
  a count beyond the buffer, an unknown frame type, or an unaligned payload.

### REQ-HUSB311-006

- The driver MUST report a finished transmit attempt exactly once, clearing the transmit flags it
  consumed.
- Inputs: the alert registers.
- Outputs: `Option<TransmitResult>`.

### REQ-HUSB311-007

- The driver MUST document that registers below `0x10` are the only ones guaranteed valid between
  a soft reset and completed initialization, and MUST expose the initialization flag so a caller
  can wait.
- Inputs: the power-status register.
- Outputs: `PowerStatus::tcpc_initial`.

### REQ-HUSB311-008

- A register field the datasheet marks *not supported* MUST NOT be modelled, and a status field
  whose meaning depends on the port's own role MUST be decoded only together with that role.
- Inputs: the datasheet's per-field support markings.
- Outputs: the status, mask, and pull types.

## Verification

### VER-HUSB311-001

- Method: integration tests read a matching pair, a mismatched product identity, and the lone
  vendor low byte.
- covers: `REQ-HUSB311-001`
- Pass condition: only the matching pair reports a HUSB311.

### VER-HUSB311-002

- Method: review the register enum against the driver's write targets, and run the transaction
  expectations of every driver test.
- covers: `REQ-HUSB311-002`
- Pass condition: no transaction addresses a register outside the standard block except the soft
  reset.

### VER-HUSB311-003

- Method: review the driver for delay, retry, and timeout constructs.
- covers: `REQ-HUSB311-003`
- Pass condition: none exist; every method returns after its own I2C transactions.

### VER-HUSB311-004

- Method: integration test asserting the exact expected transactions for a data message and for a
  retry-count override.
- covers: `REQ-HUSB311-004`
- Pass condition: the buffer write is one transaction and the frame type is a second one.

### VER-HUSB311-005

- Method: integration tests for an empty buffer, a full frame, a headerless reset frame, and each
  rejection case.
- covers: `REQ-HUSB311-005`
- Pass condition: reads match the reported count, and each malformed count is rejected with its
  typed error.

### VER-HUSB311-006

- Method: integration tests over success, discarded, failed, failed-plus-success, and no-result
  alerts.
- covers: `REQ-HUSB311-006`
- Pass condition: each outcome is classified once and the transmit flags are cleared.

### VER-HUSB311-007

- Method: review of the documented initialization window and its test coverage.
- covers: `REQ-HUSB311-007`
- Pass condition: the window is stated on `soft_reset` and `Identity` reads are not performed
  inside it by the driver.

### VER-HUSB311-008

- Method: re-read the datasheet register table against `src/registers.rs` and `src/types.rs`, and
  run the decoding tests.
- covers: `REQ-HUSB311-008`
- Pass condition: no field marked not supported is exposed, and every CC decoder takes the pull
  this port presents as an argument.

## Related ADRs

- [`docs/adr/0001-port-controller-boundary.md`](../adr/0001-port-controller-boundary.md)
- [`docs/adr/0002-compile-time-sync-and-async-selection.md`](../adr/0002-compile-time-sync-and-async-selection.md)
- [`docs/adr/0003-standard-registers-only.md`](../adr/0003-standard-registers-only.md)
- [`docs/adr/0004-identity-is-a-register-pair.md`](../adr/0004-identity-is-a-register-pair.md)
- [`docs/adr/0005-datasheet-alignment-audit.md`](../adr/0005-datasheet-alignment-audit.md)

## References

- `./IMPLEMENTATION.md`
- `./HISTORY.md`
- `../../README.md`
