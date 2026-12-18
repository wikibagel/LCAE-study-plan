# The software development lifecycle as the simplest git workflow

For someone new to git and to building software. The running example is the first Python lab, `labs/week1_build.py`.

## Watch along

[![Git & GitHub Crash Course for Beginners, freeCodeCamp with Sumit Saha, about 1h20](https://img.youtube.com/vi/mAFoROnOfHs/hqdefault.jpg)](https://www.youtube.com/watch?v=mAFoROnOfHs)

GitHub doesn't play embedded videos in markdown, so the thumbnail above links to the video. It builds up from `git init` to branching, merging, undoing changes and pull requests, which is the same ground as this page. Use the timestamps to jump to the part you need:

| Workflow step | Video chapter |
|---|---|
| Setup: local vs remote | 5:41 Git Architecture, 14:41 `git init`, 18:05 `git clone` |
| Code | 20:20 `git status`, 54:26 `git diff` |
| Commit | 21:43 `git add`, 30:22 `git commit`, 39:50 `git log` |
| Branch | 40:58 Git Branching Explained, 43:53 `git checkout` |
| Push | 55:50 Push, Fetch and Pull, 57:18 `git push` |
| Review and merge | 45:50 `git merge`, 47:43 Resolving Merge Conflicts, 1:16:48 Pull Requests and Collaboration |
| When something goes wrong | 24:30 `git reset`, 1:00:24 `git restore`, 1:09:47 `git revert` |
| Plan weeks 2 and 3 | 1:03:16 `git stash`, 1:12:18 `git rebase` |

Two things to know before you watch:

- The video uses `git checkout` to switch branches. This plan uses `git switch`, which does the same job with a clearer name.
- The pull request chapter is short (about 3 minutes) and the video doesn't cover forking. For day-to-day branching and pull requests on GitHub itself, add freeCodeCamp's 31-minute [GitHub Basics Tutorial](https://www.youtube.com/watch?v=x0EYpi38Yp4): creating a repo, making a branch, and opening and merging a pull request.

## The idea in one picture

```
plan -> branch -> code -> test -> commit -> push -> review -> merge -> release -> monitor
  ^                                                                                  |
  +------------------------ the next change starts here <----------------------------+
```

Software development is a loop, not a line. You change something, check it, ship it, watch how it behaves, then change something else. Git gives each turn of the loop two things: a safe place to work (a **branch**) and a permanent record of what changed (a **commit**).

The simplest workflow uses just two kinds of branch:

- **`main`**: always works. Only finished, checked changes land here.
- **a short-lived branch per change**: you make it, finish the change, merge it into `main`, delete it.

## Vocabulary

| Term | Meaning |
|---|---|
| Repository (repo) | The project folder plus its full history, stored in a hidden `.git` folder |
| Commit | A saved snapshot of your changes, with a message saying why |
| Branch | A movable label pointing at a line of commits; lets you work without touching `main` |
| Staging area | Where you collect the changes that go into the next commit (`git add`) |
| Remote / `origin` | The copy of the repo on GitHub |
| Push / pull | Send your commits to the remote / bring new commits from it |
| Pull request (PR) | A GitHub page that shows a branch's changes so they can be reviewed before merging |
| Merge | Combine a branch's commits into another branch, usually `main` |
| Tag | A permanent name for one commit, such as a release |

## Walkthrough: one change to the week 1 lab

The change: make the basic agent stop after 2 tool calls instead of 3. It is small on purpose. Small changes are easy to check, review and undo.

### 1. Plan

Write one sentence describing the change and why: "Lower the tool-call limit to 2 so the FAQ agent can't loop." If you can't say it in a sentence, split it into smaller changes. For bigger work, open a GitHub issue to hold the plan (`gh issue create`).

### 2. Branch

```bash
git switch main
git pull                     # start from the latest main
git switch -c week1-build    # create the branch and move onto it
```

Everything from here happens on `week1-build`. `main` stays untouched and working.

### 3. Code

In `labs/week1_build.py`, change `ToolCallLimitMiddleware(run_limit=3)` to `run_limit=2`. Then look at what changed:

```bash
git status     # which files changed
git diff       # exactly which lines changed
```

### 4. Test

```bash
uv run python labs/week1_build.py
```

Check that it runs without errors and the answer still mentions the refund time (5 business days). That is a manual test. In week 2 you automate the same idea with a dataset and evaluators: a test is just a repeatable check that the change did what you meant and broke nothing.

### 5. Commit

Git has a **staging area**. `git add` chooses what goes into the next commit; `git commit` saves it.

```bash
git diff                              # read your own change one more time
git add labs/week1_build.py
git commit -m "Lower tool call limit to 2 in the basic agent"
git log --oneline                     # your commit is now at the top
```

Rules of thumb:

- One logical change per commit.
- Write the message in the imperative ("Lower...", "Add...", "Fix...") and say what and why.
- Add files by name. Avoid `git add .` until you are sure what it will pick up.
- Never commit `.env`. It holds your API keys, and `.gitignore` is there to keep it out.

### 6. Push

```bash
git push -u origin week1-build
```

The first push of a branch needs `-u`, which links it to the remote. After that, plain `git push` is enough. Pushing also backs up your work.

### 7. Review

```bash
gh pr create --fill     # or use the "Compare & pull request" button on GitHub
```

The PR page shows the diff. Even working alone, read it as if someone else wrote it. Look for leftover `print` calls, anything secret, and changes you didn't mean to make. With a team, this is where a teammate comments before the change reaches `main`.

### 8. Merge

```bash
gh pr merge --merge --delete-branch     # or the Merge button on GitHub
git switch main
git pull                                # bring the merged result to your laptop
```

`main` now contains the change, and the short-lived branch is gone. If the branch is still around locally, `git branch -d week1-build` removes it.

### 9. Release

A release is a known-good point you can name and return to:

```bash
git tag week1-done
git push origin week1-done
```

In week 3 you deploy the agent to LangSmith from this repo. A tag is how you say exactly which commit you shipped.

### 10. Monitor, then loop

Run the agent with tracing on and read the traces in LangSmith. Suppose a question needs three lookups and the new limit cuts the agent off. That is a bug found in production, and it starts the next turn of the loop: write the one-sentence plan, create a branch such as `fix-tool-limit`, and go through steps 2 to 9 again. Never fix it directly on `main`.

## How this maps to the exam's lifecycle

The LCAE exam organizes everything around the Agent Development Lifecycle. It is the same loop.

| LCAE domain | Workflow steps | In this repo |
|---|---|---|
| Build | Plan, branch, code, commit | `labs/week1_build.py` |
| Test | Test, review | `labs/week2_test.py` (datasets and evaluators) |
| Deploy | Push, merge, release | `agent/graph.py`, `langgraph.json`, `labs/week3_deploy.py` |
| Monitor | Monitor, then loop | `labs/week4_monitor.py` |

## When something goes wrong

| Situation | Fix |
|---|---|
| Edited a file and want the old version back (not committed) | `git restore labs/week1_build.py` |
| Staged the wrong file | `git restore --staged <file>` |
| Typo in the last commit message (not pushed) | `git commit --amend` |
| Committed on `main` by mistake (not pushed) | `git switch -c my-branch`, then `git switch main`, then `git reset --hard origin/main`. The first command keeps your commit safe on the new branch. |
| Think you lost commits | `git reflog` lists where HEAD has been; you can usually get back to it |

Merge conflicts, `rebase` and the other undo tools are covered in weeks 2 and 3 of the plan.

## Habits to keep

- Run `git status` before every commit and `git diff` before every `git add`.
- Keep branches short-lived and changes small.
- Commit often locally; push at least at the end of every work session.
- Keep `main` working at all times.
- Log new commands, with a gotcha for each, in `notes/git.md`.
