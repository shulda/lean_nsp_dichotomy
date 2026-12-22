# Network satisfaction problem dichotomy — Lean formalization

[![Lean CI](https://github.com/shulda/lean_nsp_dichotomy/actions/workflows/lean.yml/badge.svg)](https://github.com/shulda/lean_nsp_dichotomy/actions/workflows/lean.yml)

A machine-checkable proof that the network satisfaction problem of a countable homogeneous triangle-normal finite-coloured, finitely sorted structure is in P or NP-complete. Colours need not be symmetric. The input permits all typed binary lists of colours and unary sort guards.

The main theorem is [`NspFormalization.StandardNativeProductSchedule.dichotomy`](NspFormalization/StandardNativeAsymmetricDichotomy.lean), proved by [`StandardNativeStrictBatchDichotomy.dichotomy`](NspFormalization/StandardNativeStrictBatchDichotomy.lean). It uses the actual CSLib notions of P and NP-completeness, not an abstract surrogate for tractability. An extended result in the same file also describes the nonhard branch.

## Reading the formalization

- [Researcher's guide](docs/wiki/Home.md) — a readable entry point, exact scope and statement, mathematical definitions and proof architecture.
- [GitHub Wiki](https://github.com/shulda/lean_nsp_dichotomy/wiki) — the same documentation when published.
- [Verification](docs/wiki/Verification.md) — pinned dependencies, checks and limitations.
- [Provenance and scope](docs/wiki/Provenance.md) — AI use, statement fidelity and verification scope.

## Checking the proof

Install elan and use the exact Lean version in `lean-toolchain`. The committed Lake manifest pins CSLib Frontier, CSLib and Mathlib; do not run `lake update`.

```bash
bash tools/prepare-dependencies.sh
lake --wfail --rehash build
lake env lean Audit.lean | tee audit.log
python3 tools/check-external-axioms.py Audit.lean audit.log
```

The root `NspFormalization.lean` imports the final theorem and its transitive dependencies only. The proof files are migrated unchanged from the previously checked source snapshot. The audit checks the main statements against the standard Lean axiom allowlist. For a stable reference use a full commit SHA (rather than the moving main branch).

The formalization was developed largely autonomously by AI as a proof verification and discovery exercise; it is not intended as a polished reusable Mathlib library. The repository is not currently a Palomar-registered entry.
