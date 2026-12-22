# CBS project instructions
## Scope and authority
- This is a specification-first project. Read docs/baseline and the decision register before planning implementation. Treat all R-07–R-40 as OPEN until explicit approval is recorded. An agent cannot approve its own proposal; silence is not approval.
- P0: Drupal priority; EN/RU/ZH (simplified Chinese candidate zh-CN); no n8n; no user accounts, payment or cart in the baseline draft. P1/P2 are separate gates. Do not expand scope.
- Preparation permitted: draft documentation, isolated synthetic test fixtures, traceability, research, reversible experiments expressly identified as such. Never deploy, publish, change production data, purchase services or send data to external systems without explicit authorization.
- Before product code: approved requirement IDs, relevant decided R IDs, scope and testable acceptance criteria in the ticket. Stop and record each conflict or missing decision; continue only unrelated work. Runtime/tool permission is not product approval.
## Engineering rules
- Prefer Drupal core APIs; place critical business logic in services, not templates. Preserve UUID, Decimal semantics, UTC, access checks, idempotency and transactional quantity invariants.
- Never expose application, contact, allocation or private file data in public views, APIs, logs, analytics, cache or search. Use synthetic data only until legal and operational approval.
- Provide EN/RU/ZH UI variants; test translation and public access independently. No invented commercial claims, prices or partners.
- Avoid secrets in Git; review dependencies, migrations, role changes and rollback separately. Never weaken a test merely to obtain green CI.
- Before reporting: execute relevant available checks; distinguish passed, failed, blocked, not run. Give changed files, requirement IDs, tests, open risks and decisions; avoid declaring acceptance.

## Current increment — infrastructure only
- Latest user-approved SEO text: docs/spec/SEO_MVP.md. Treat CBS-SEO-01–06 as baseline requirements; approval of this block does not approve other R decisions.
- The repo is a disposable candidate, not a product release. Only local synthetic instances; do not connect a live domain, publish site, create webmaster accounts, or submit URLs yet.
- Run `make check` before a change is reported; when Docker is available also run `make smoke`. Never mark unexecuted runtime or regional checks PASS.
- Keep feature branches tied to ticket ID and test evidence; commit composer.lock when updating dependencies via reviewed change request, never update on deploy.
