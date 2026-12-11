---
name: verify
description: Iteratively run linting, type-checking, testing, building, and Expo native prebuild checks, fixing issues until the project is clean. Trigger with /verify, verify, or /prebuild.
---

# Verification, Prebuild & Code Health Gate

Run non-interactive linting, static analysis, unit/integration testing, packaging builds, and Expo native prebuild checks iteratively, diagnosing and correcting errors until the project is clean.

## Ownership and boundaries

- Discover configured commands/toolchains through the [context guide](../docs/context.md) and run them non-interactively. Use shell-appropriate environment syntax and supported flags (`CI=true` is an intent, not portable PowerShell assignment syntax). Report absent or inapplicable stages without claiming success or installing tooling just to fill a stage.
- **Avoid Destructive Auto-Fixes (`--fix`):** Do not run broad `--fix` commands blindly (such as `eslint --fix` or `expo install --fix`). Auto-fixes can introduce cascading AST changes, disrupt runtime semantics, or break native EAS build parity. Review project-level `lint.md` (e.g. `docs/lint.md`) and package constraints first, preferring targeted manual corrections.
- **Native Artifact Hygiene (Expo / Mobile):** Detect managed/prebuild versus authored native directories before running native regeneration. Preserve tracked native sources; run `expo prebuild --clean` only in a disposable checkout or with explicit authorization and preserved native edits. On Windows, skip macOS-only iOS `pod install` automatically while still validating asset paths, bundle identifiers, and `app.config.*` plugins.
- Maximum 3 fix-and-check iterations per stage. If unresolved after 3 attempts, halt and report the specific blocker.
- Preserve existing runtime contracts; do not silence type checkers with broad `any` casts or disable lint rules indiscriminately.

## Inputs and handoffs

- Project configuration and tooling:
  - **Node/TS:** `package.json`, `tsconfig.json`, `docs/lint.md` (`pnpm`, `npm`, `yarn`, `bun`; monorepo filters when applicable).
  - **Expo / React Native:** `app.json`, `app.config.*`, `eas.json` (`expo doctor`, `expo export`, `expo prebuild`).
  - **Python:** `pyproject.toml`, `requirements.txt` (`ruff`, `mypy`, `pytest`).
  - **Rust/Go/Other:** `Cargo.toml` (`clippy`, `cargo test`), `go.mod` (`golangci-lint`, `go test`).

## Approach

1. **Linting & Code Style:** Run the project linter in check/diagnostic mode first. Review diagnostics against `docs/lint.md` and apply targeted manual edits conforming to repository conventions.
2. **Type-Checking:** Run static type analysis (`tsc --noEmit`, `mypy`, etc.). Trace type contracts and resolve mismatches while preserving runtime semantics.
3. **Testing:** Execute unit and integration tests. Fix underlying implementation bugs on failure; update test assertions only when the contract intentionally changed.
4. **Build & Package:** Execute bundling or compilation commands and fix bundling, asset resolution, or linking errors.
5. **Expo / Native Prebuild Gate (opt-in — only when `/prebuild` or prebuild validation is explicitly requested):**
   - Run `expo doctor` and resolve dependency mismatches deliberately against compatible versions rather than blind `--fix`.
   - Validate production JS bundling (`expo export --platform all`).
   - Run `expo prebuild --clean` only under the native-source safeguards above; otherwise run non-destructive config inspection (`expo config`) and report why clean regeneration was skipped.

## Recovery and completion

- If a failure cannot be resolved within 3 iterations, produce a concise diagnostic report stating the failing command, error log excerpt, and attempted remedies.

Report back concisely to the user.
