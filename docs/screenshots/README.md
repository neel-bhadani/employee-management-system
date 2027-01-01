# Evidence still needed

No images captured here. Save genuine PNGs relative to this directory. Hide tokens and private information. Use a system screenshot shortcut to capture the indicated window after each command or action.

## application/

Follow [browser setup](../INSTALLATION.md) for automated capture or use a fresh demo database. Capture the following states.

1. 01-dashboard.png — initial totals and recent employees
2. 02-employee-registration.png — Add employee with valid fields before saving
3. 03-employee-listing.png — save and reload the directory
4. 04-employee-details.png — View the new record
5. 05-employee-update.png — Edit with changed name before saving
6. 06-employee-delete.png — Delete with name visible before confirming
7. 07-search-filter.png — cancel, search name and select department and status
8. 08-mobile-responsive.png — clear filters and set browser device mode to 390 × 844

## git/ and testing/

Run in the repository root. Enlarge terminal text and capture the command with its output.

|File|Command|
|---|---|
|git/01-git-status.png|git --version && git status|
|git/02-git-branches.png|git branch -a && git branch --merged main|
|git/03-git-commit-history.png|git log --oneline|
|git/04-git-merge-history.png|git log --merges --oneline && git log --oneline --graph --decorate --all|
|git/05-git-remote.png|git remote -v|
|testing/01-automated-tests.png|python3 -m unittest discover -s tests -v|
|testing/02-test-results.png|node tests/query.cjs|

## github/

Open the target repository after publication. Capture 01-github-repository.png on Code, 02-github-branches.png under Branches and 03-github-commits.png under Commits. Before merging capture 04-pull-request.png on the open PR. After merging capture 05-merged-pull-request.png showing the merged badge and URL. Capture 06-github-readme.png on the rendered README. Review and commit verified images and link them in README.
