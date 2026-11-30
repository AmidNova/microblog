## Summary

<!-- What does this PR change, and why? One or two sentences. -->

Closes #

## Type

- [ ] `test` — new or updated tests
- [ ] `feat` — new feature (TDD)
- [ ] `fix` — defect fix
- [ ] `ci` — pipeline / workflow
- [ ] `docs` — documentation
- [ ] `chore` — tooling, config, dependencies

## Test levels touched

- [ ] Unit
- [ ] Integration
- [ ] API (pytest / Newman)
- [ ] UI (Playwright)
- [ ] BDD (pytest-bdd)

Manual test case IDs covered (e.g. `TC-AUTH-03`):

## TDD evidence (feature PRs only)

<!-- List the commits for each step. Merge this PR with "Rebase and merge" so they stay in history. -->

- Red: 
- Green: 
- Refactor: 

## Checklist

- [ ] Tests pass locally (`pytest`)
- [ ] Coverage did not decrease
- [ ] No real network calls in tests (Elasticsearch, Redis, translator, SMTP are mocked)
- [ ] New tests carry a `@pytest.mark.tc("TC-...")` marker where they automate a manual case
- [ ] Docs / test plan updated if behaviour changed

## AI usage

<!-- Needed for the final report (which parts were written by AI, %, which AI). -->

- AI used: <!-- none / Claude / ChatGPT / Copilot / ... -->
- What it produced: <!-- e.g. first draft of fixtures, reviewed and edited -->
- Estimated share of this PR: <!-- 0% / ~25% / ~50% / ~75% / ~100% -->
