#!/usr/bin/env python3
"""Verify that the checked-in required checks match the Rust CI job names."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
GATES_PATH = ROOT / ".github" / "quality-gates.json"
WORKFLOW_PATH = ROOT / ".github" / "workflows" / "ci.yml"
EXPECTED_RUST_JOBS = ("fmt", "clippy", "test", "docs", "msrv", "package")
EXPECTED_CHECKS = list(EXPECTED_RUST_JOBS)


def fail(message: str) -> int:
    print(f"quality-gate: {message}", file=sys.stderr)
    return 1


def main() -> int:
    gates = json.loads(GATES_PATH.read_text(encoding="utf-8"))
    if gates.get("branch") != "main":
        return fail("quality gates must target main")
    if gates.get("required_checks") != EXPECTED_CHECKS:
        return fail("required checks must be the six Rust CI jobs")
    if gates.get("required_review_count") != 0:
        return fail("required review count must be zero")
    if gates.get("require_signed_commits") is not True:
        return fail("verified signed commits must be required")

    branch_protection = gates.get("branch_protection", {})
    if branch_protection.get("pull_request_only") is not True:
        return fail("main must remain pull-request-only")
    if branch_protection.get("restrict_administrators") is not True:
        return fail("administrators must be subject to the main branch gate")
    if branch_protection.get("allow_force_pushes") is not False:
        return fail("force pushes must remain disabled")
    if branch_protection.get("allow_deletions") is not False:
        return fail("branch deletions must remain disabled")

    workflow = WORKFLOW_PATH.read_text(encoding="utf-8")
    if not re.search(r"^name: Rust CI$", workflow, re.MULTILINE):
        return fail("ci workflow must be named Rust CI")
    jobs_section = workflow.split("\njobs:\n", maxsplit=1)[1]
    jobs = re.findall(r"^  ([a-z][a-z0-9-]*):$", jobs_section, re.MULTILINE)
    if tuple(jobs) != EXPECTED_RUST_JOBS:
        return fail(f"ci jobs drifted: expected {EXPECTED_RUST_JOBS}, found {tuple(jobs)}")
    for job in EXPECTED_RUST_JOBS:
        if not re.search(
            rf"^  {re.escape(job)}:\n    name: {re.escape(job)}$", workflow, re.MULTILINE
        ):
            return fail(f"ci job {job} must retain its stable display name")

    print("quality-gate: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
