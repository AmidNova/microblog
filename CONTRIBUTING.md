# Contributing

Team rules for the II.3525 test automation project on Microblog.

## Workflow

1. Pick or create an issue (templates: **Defect**, **Task**).
2. Branch from `main`:

   | Prefix | Use |
   |---|---|
   | `test/` | new or updated tests |
   | `feat/` | new feature, built with TDD |
   | `fix/` | defect fix |
   | `ci/` | pipeline / workflow |
   | `docs/` | documentation |
   | `chore/` | tooling, config, dependencies |

   Example: `test/api-users-validation`, `feat/api-posts-list`.
3. Open a PR early (draft is fine). Fill in the template, including **AI usage**.
4. One approving review from a teammate + green CI + resolved conversations, then merge.

`main` is protected: no direct pushes, no force pushes.

## Commit messages

[Conventional Commits](https://www.conventionalcommits.org/): `type(scope): summary`.

```
test(api): cover POST /api/users with null body
feat(api): add GET /api/posts with pagination
fix(api): return 400 when request body is not a JSON object
ci: add nightly schedule
```

## TDD commits

Each TDD feature is a sequence of small commits, one per step, so the cycle is visible in history:

```
test(api): GET /api/posts returns paginated posts      <- red (fails)
feat(api): implement GET /api/posts                     <- green (passes)
refactor(api): extract pagination helper                <- refactor (still green)
```

Merge TDD PRs with **Rebase and merge** so these commits stay on `main`. Everything else: **Squash and merge**.

## Defects

- One issue per defect, using the **Defect** template.
- Labels: `defect` + one `sev:*` + one `area:*` + one `technique:*`.
- Write a failing test marked `@pytest.mark.xfail(reason="#<issue>", strict=True)` and add `status:xfail`. Remove the marker in the PR that fixes it.
- Mirror the defect in the Notion **Defects** database.

## Definition of done

- Tests merged to `main` through a reviewed PR
- CI green
- Manual test case IDs linked with `@pytest.mark.tc("TC-...")` where relevant
- Notion task updated
