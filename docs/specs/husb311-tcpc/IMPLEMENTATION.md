# HUSB311 TCPC Driver Implementation

> The contract lives in `./SPEC.md`; this file records coverage, progress, and gaps.

## Current Status

- Implementation: complete for the contract in `./SPEC.md`.
- Lifecycle: active.
- Catalog note: first topic for this crate.

## Implementation Coverage

- `REQ-HUSB311-001`: `Identity` and `Identity::is_husb311` in `src/types.rs`; `Husb311::identity`
  in `src/driver.rs`; tests `identity_requires_the_complete_vendor_and_product_pair`,
  `identity_reads_three_pairs_and_names_the_part`, `identity_does_not_accept_the_vendor_low_byte_alone`.
- `REQ-HUSB311-002`: `Register` in `src/registers.rs`; every write target in `src/driver.rs`.
- `REQ-HUSB311-003`: no delay, retry, or timeout construct exists in `src/driver.rs`.
- `REQ-HUSB311-004`: `Husb311::transmit` and `Husb311::transmit_with_retries`; tests
  `transmit_writes_the_buffer_in_one_transaction_then_the_frame_type`,
  `transmit_honours_an_explicit_retry_count`.
- `REQ-HUSB311-005`: `Husb311::receive`; tests `receive_reports_no_message_for_an_empty_buffer`,
  `receive_reads_only_the_reported_byte_count`, `receive_accepts_a_headerless_reset_frame`,
  `receive_rejects_a_count_that_cannot_hold_a_header`, `receive_rejects_a_count_beyond_the_buffer`,
  `receive_rejects_an_unaligned_payload`, `receive_rejects_a_frame_type_the_controller_never_sends`.
- `REQ-HUSB311-006`: `Husb311::take_transmit_result`; tests
  `take_transmit_result_classifies_each_outcome_and_clears_the_flags`,
  `take_transmit_result_reports_nothing_without_a_finished_attempt`.
- `REQ-HUSB311-007`: `Husb311::soft_reset` documentation and `PowerStatus::tcpc_initial`; test
  `status_registers_decode_the_documented_bits`.
- `REQ-HUSB311-008`: `CcPull`, `CcObservation`, the trimmed `PowerStatus`, `FaultStatus`, and
  `PowerStatusMask` in `src/types.rs`; tests `cc_status_decodes_per_role`,
  `cc_pull_encodings_match_the_role_control_register`, `status_decoders_report_each_documented_bit`.

## Verification Commands

- `cargo test --no-default-features`
- `cargo test --no-default-features --features async`
- `cargo clippy --all-targets --no-default-features --features async -- -D warnings`
- `python3 scripts/check_quality_gates.py`

## Remaining Gaps

- No hardware validation: the register semantics are taken from the vendor documentation and are
  exercised only against a mock I2C bus. A board run is required before a release claims them.
- The datasheet documents `111b` as "Transmit BIST Carrier Mode 2" in the transmit frame-type
  field. That value is not modelled, so a caller cannot send BIST carrier mode through
  [`crate::FrameType`].
- The soft reset at `0xA0` has no basis in the datasheet; see ADR 0005.
- Read-only capability registers, the power and fault action controls, and fault-status interrupt
  masking are not covered; see ADR 0003.
- No release pipeline is configured; the crate has never been published.
