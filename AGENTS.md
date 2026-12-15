# Repository guidance for coding agents

Before changing this repository, read `README.md`, `TASKS.md`, and the relevant design notes under `docs/architecture/`. Follow the current branch/status supplied by the workspace; do not infer branch state from old pasted reports.

## Product and evidence boundaries

- CyberGuardian is currently a local defensive dashboard/control plane with simulations, bounded read-only observations, offline import/replay, and an opt-in fixed-scenario VM lab. Do not describe it as a complete firewall, antivirus, production IDS/IPS, or general-purpose honeypot.
- Verify claims against the implementation and tests. Clearly distinguish working code, simulation, proposal, and unverified integration.
- Do not install system services, change firewall/network settings, scan arbitrary targets, or run privileged security actions as part of normal development or onboarding.
- Keep browser actions allowlisted, bounded, auditable, and explicit about scope. New mutations need a visible preview, meaningful user approval, and a tested recovery/rollback path.
- Do not collect secrets, file payloads, or unnecessary personal data in state, logs, or scores.

## PLAY interaction principles

Use `docs/architecture/PLAY_CYBERGUARDIAN.md` as the current cross-product proposal. Prefer intent-first guidance, progressive disclosure, contextual navigation, and understandable explanations over exposing every setting by default. Deterministic code validates and executes actions; AI may interpret intent and explain evidence, but must not invent measurements or bypass authorization.

A universal action control may reveal context or perform a previously authorized, reversible low-risk action. Gestures must have visible and accessible alternatives. No hidden gesture may execute a consequential or security-sensitive mutation; those actions require explicit confirmation and a way to cancel or recover.

## Integrations, licensing, and repository scope

- Inspect existing files and conventions before adding architecture, UI, or workflow structure. Prefer extending current docs and task records over creating parallel systems.
- This checkout does not contain MUSCAL's source or a verified plugin SDK. Do not invent MUSCAL API/manifest fields. If the MUSCAL repository is unavailable, document the blocker and keep work in CyberGuardian repository scope.
- There is no top-level CyberGuardian license in the current repository. Do not copy or redistribute CyberGuardian source on the assumption that it is permissively licensed. Do not copy third-party implementation code without verifying the applicable license, attribution, and distribution obligations.
- Prefer optional, separately operated security components behind narrow adapters. Process separation alone is not a legal or security guarantee.

## Tests and documentation

- Add dependency-free tests for core behavior and security boundaries where feasible; run `python3 -m unittest discover -s tests -v`, `node --check web/app.js`, and `git diff --check` after relevant changes.
- If a test requires QEMU, a privileged OS integration, or a live external service that is unavailable, add a bounded mock/unit test and mark the real acceptance test as outstanding. Never imply that a mock proves the live integration works.
- Update `TASKS.md` when a design decision, implementation boundary, or acceptance criterion changes. Keep claims in the README aligned with actual behavior.
