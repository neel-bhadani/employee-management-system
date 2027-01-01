# Development record

Remote clone failed before refs could be inspected. A separate local repository started at 79d27aa with the requested origin. No imported history was found. Git identity is Codex at localhost in this repository only.

Feature branches started from local main. Each change was staged by path and checked with git diff --cached --check and diff statistics. Local non-fast-forward merges retained the branches. The following snapshot precedes the documentation merge.

```
f9a68b4 chore: document runtime and exclude local data
79d27aa chore: initialize employee management project
3f57caa feat: persist employees with generated codes and first-run fixtures
bb6b907 feat: validate and register employees with bound parameters
d292a5d feat: list newest registrations first
61dc86e feat: retrieve individual records by numeric ID
6058cee feat: update validated employee fields and modification time
c22fa39 feat: delete by ID and detect missing records
797749d feat: combine directory filters, sorting and pagination
5f10426 feat: compute dashboard totals independently of filters
9bfb8fc feat: export directory CSV with spreadsheet formula guards
69bca4d feat: expose transactional REST routes and serve allowlisted assets
9f368e1 feat: connect responsive dashboard, employee dialogs and directory actions
180c264 test: cover WSGI requests, persistence and directory calculations
48e72b3 fix: order fractional salaries by numeric value
09e0eea test: add isolated Playwright demo and screenshot capture
feature/browser-checks 09e0eea
feature/csv-export 9bfb8fc
feature/dashboard 5f10426
feature/database-setup 3f57caa
feature/decimal-sort 48e72b3
feature/documentation e66365d
feature/employee-delete c22fa39
feature/employee-details 61dc86e
feature/employee-listing d292a5d
feature/employee-registration bb6b907
feature/employee-update 6058cee
feature/project-setup f9a68b4
feature/responsive-ui 9f368e1
feature/rest-api 69bca4d
feature/search-filter 797749d
feature/testing 180c264
e66365d Merge feature/browser-checks
c761c7e Merge feature/decimal-sort
2d0778a Merge feature/testing
7e72d7b Merge feature/responsive-ui
4b96a31 Merge feature/rest-api
92ec8ba Merge feature/csv-export
47bf963 Merge feature/dashboard
baeb682 Merge feature/search-filter
200810c Merge feature/employee-delete
238d305 Merge feature/employee-update
c2e45ef Merge feature/employee-details
ad85522 Merge feature/employee-listing
6387948 Merge feature/employee-registration
551407c Merge feature/database-setup
74c0386 Merge feature/project-setup
```

The final documentation is on feature/documentation. Inspect live history with
`git log --oneline --graph --decorate --all` and `git branch --merged main`.

## Publication pending

No PR URL or GitHub review exists for this work. Both gh pr list attempts failed to connect.
After connectivity and authentication return, run git fetch origin and inspect all remote refs first. If remote history exists, preserve it and integrate on a new branch based on the actual default branch, reviewing conflicts before pushing. Never force-push.

For a confirmed empty remote, publish the root commit as main with
`git push origin 79d27aa:refs/heads/main`, then push feature refs with
`git push origin 'refs/heads/feature/*:refs/heads/feature/*'`.
Publish the completed local main as a review branch with
`git push origin main:refs/heads/review/directory`.
Open a PR with `gh pr create --base main --head review/directory`. Describe CRUD, persistence, test results, limits and verified screenshots. Review gh pr diff and gh pr checks, check repository rules and mergeability, then use gh pr merge NUMBER --merge. Keep branches. Fetch and fast-forward local main. Verify with gh pr list --state all and gh pr list --state merged. Record the URL and repeat installation and tests from a new GitHub clone.

## Follow-up branch

feature/browser-verification starts at local main 16f1805. It remains unmerged for GitHub review. The earlier root-only publication example is superseded for this branch. Verify the remote history first. If the remote is empty or compatible, push the existing main and feature branches without force, then open the PR from feature/browser-verification into main. Review the workflow results and add verified evidence to the branch before merging.
