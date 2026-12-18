# LCAE Study Plan

A hands-on study plan for the LangChain Certified Agent Engineer (LCAE) exam. It follows the exam's four domains (build, test, deploy, monitor) with a Python lab each week, and it also teaches the two skills that work needs: **Python**, through a primer and the labs, and **git**, through a terminal-based track that runs alongside them. By the end you will have prepared for the exam, built and evaluated a small agent, and shipped it from a repo you managed yourself.

Start here:

- [LCAE exam page](https://academy.langchain.com/pages/certifications-lcae): registration, the exam guide, the free practice exam and the prerequisite courses
- [Pythonic Essentials](guides/pythonic-essentials.md): a practical Python primer to read before week 1
- [uv: Python projects without the global-install wall](guides/uv.md): why `pip install` gets rejected on Linux and how uv replaces the old tools
- [The software development lifecycle as the simplest git workflow](guides/sdlc-git-workflow.md): a git primer with a video, built on the week 1 lab

## About the exam

The [LangChain Certified Agent Engineer exam](https://academy.langchain.com/pages/certifications-lcae) has 40 questions in 120 minutes, 28 to pass, and is semi-open-book (LangChain-owned sites only). Four domains at 25% each. Details in [exam guide notes](materials/exam-guide-notes.md), links in [links](materials/links.md).

## Approach

- The exam is open-book on the docs, so train for fast lookup, not memorization. Know where each topic lives in docs.langchain.com and smith.langchain.com.
- Everything is hands-on in a free LangSmith workspace. Build one small agent early and carry it through all four domains: build it, evaluate it, deploy it, monitor it.
- Take the free practice exam first to find weak domains, then again at the end.

## Plan (about 4 weeks, one domain per week; stretch or compress as needed)

| Week | Domain | Course | Hands-on with the running agent | Exit check |
|---|---|---|---|---|
| 0 | Baseline | LCAE practice exam | Take it cold; note weak domains | Score per domain |
| 1 | Build | Intro to LangChain (Python); Intro to Deep Agents | Build the same task with `create_agent` and with `deepagents`; add middleware; write an AGENTS.md and a SKILL.md; try a sandbox | Explain when to pick `create_agent` vs `deepagents`; list what middleware can hook |
| 2 | Test | Improving Agents With Evals | Make a dataset from traces; write one code evaluator and one LLM-as-judge; run an experiment; add a failing example to the dataset | Say when code vs judge, online vs offline; read an experiment diff without overfitting |
| 3 | Deploy | Building and Deploying Managed Agents; Intro to LangSmith Agent Server | Deploy to LangSmith Deployment; create a revision; exercise assistants, threads, runs; set secrets; add auth | Define graph / deployment / revision / assistant / thread / run from memory; authn vs authz; storage durability |
| 4 | Monitor | Monitoring Production Agents | Group traces into threads; check cost attribution; set up Online Evals, an Insights run, and one alert | Online Evals vs Insights; where cost and sentiment show up |
| 5 | Review | LCAE practice exam | Retake; reread weak areas; drill doc navigation under a timer | Practice score comfortably above 70% (28/40) |

## Python labs

One small support-FAQ agent ([`labs/common.py`](labs/common.py)) carries through every week, so each lab builds on the last. Python 3.11+, managed with `uv`. New to Python? Read [Pythonic Essentials](guides/pythonic-essentials.md) before week 1, and the [uv guide](guides/uv.md) for how the setup below works.

| Week | Script | What it does |
|---|---|---|
| 1 Build | [`labs/week1_build.py`](labs/week1_build.py) | Same task with `create_agent` (middleware: dynamic prompt, tool-call limit, summarization) and `create_deep_agent`; commented hooks for AGENTS.md and SKILL.md |
| 2 Test | [`labs/week2_test.py`](labs/week2_test.py) | Creates a dataset, a code evaluator and an LLM-as-judge evaluator, runs a LangSmith experiment |
| 3 Deploy | [`agent/graph.py`](agent/graph.py), [`langgraph.json`](langgraph.json), [`labs/week3_deploy.py`](labs/week3_deploy.py) | Graph entry point and config for LangSmith Deployment; SDK script exercising assistants, threads, runs |
| 4 Monitor | [`labs/week4_monitor.py`](labs/week4_monitor.py) | Generates traces grouped into threads and totals tokens and cost; UI exercises for Online Evals, Insights, alerts |

Each script ends with exercises. Write your answers in the matching file under [`notes/`](notes/) (`week1.md` and so on), which is also a good place to collect doc links for the open-book exam.

Setup:

```bash
uv sync
cp .env.example .env     # add LANGSMITH_API_KEY and a model (or NEBIUS_API_KEY + NEBIUS_MODEL)
uv run python labs/week1_build.py
uv run langgraph dev     # week 3 local test
```

## Git in the terminal

New to git? Read [the SDLC git workflow guide](guides/sdlc-git-workflow.md) first: it walks the whole development loop on the week 1 lab.

Each Python lab gets its own branch, and each week adds one git skill, all from the terminal (`gh` for pull requests is optional). Week 3 deploys from a repo, so this repo is the thing you ship. Record commands and what they did in [`notes/git.md`](notes/git.md).

| Week | Branch | Git skills | Practice |
|---|---|---|---|
| 0 | `main` | `git config`, `status`, `add`, `commit`, `log`, `diff`; `.gitignore` | Commit the baseline score in `notes/week0.md`; check `.env` never shows in `git status` |
| 1 | `week1-build` | `git switch -c`, small commits, `restore`, `diff --staged`, merge with `--no-ff`, delete a merged branch | One commit per lab step (basic agent, deep agent, middleware); merge when done |
| 2 | `week2-test` | `push -u`, pull requests (`gh pr create`), `stash`, `rebase`, resolving a conflict | Edit the same prompt line on `main` and on the branch, then rebase and resolve it |
| 3 | `week3-deploy` | `log --oneline --graph`, `commit --amend`, `reset` (soft vs mixed), `revert`, `reflog`, `tag` | Break the graph on purpose, undo it three ways, tag the deployed commit |
| 4 | `week4-monitor` | `bisect`, `blame`, `cherry-pick`, `rm --cached`, `worktree` | Use `bisect` to find the commit that broke a lab; remove an accidentally staged file |
| 5 | `main` | Clean history, release tag | Write a changelog from `git log`; tag `v1.0` |

**Week 5: from `git` to `gh`.** `git` is the core skill and works with any host. `gh` is GitHub's CLI layered on top: it handles pull requests, issues and Actions runs without the browser. Once the git basics feel natural, switch the GitHub chores to `gh`: `gh auth login`, `gh repo view`, `gh pr create`, `gh pr list`, `gh pr checkout`, `gh pr merge`, `gh issue create`, `gh run watch`. Open and merge a PR for each week's branch that way, and log the commands in `notes/git.md`.

Habits to keep: small commits with imperative messages, `git status` before every commit, never commit `.env`, and read `git diff` before `git add`.

## Optional Nebius lab slot (weeks 1 to 3)

Nebius works best as a complement to LCAE, not a competitor. LCAE is the credential with breadth (build, test, deploy, monitor). Nebius's Agentic AI Builder is vendor-scoped to Token Factory and Tavily, so its main value here is a cheap, hosted, OpenAI-compatible backend to run your LangChain agents against, plus a low-stakes side credential for $1 while the early-bird price lasts. The overlap (agents, RAG, tool use, search) means the LCAE work covers most of it.

- Join the Nebius AI Builder Program for credits.
- Point the week 1 agent at a Token Factory model through its OpenAI-compatible endpoint (change base URL and API key in the OpenAI-style chat client); reuse that agent for evals in week 2.
- Take the free Nebius Agentic AI Builder course; sit the $1 Agentic AI Builder and Agentic Web Search exams when convenient. Confirm the price at checkout, and note you must take an exam within 7 days of registering.
- Priority: LCAE first. Nebius is extra practice and a side credential.

## Claude Academy (free)

[Claude Academy](https://academy.claude.com/) is Anthropic's free, self-paced course site (it replaced the old anthropic.skilljar.com site in August 2026). It needs only a free Claude account. Pass a course's quizzes and you earn a completion badge with a PDF, a LinkedIn share button and a public verify link; most courses award one. If you earned certificates on the old Skilljar site, you can import them using the same email address.

It pairs well with this plan: [Building with the Claude API](https://academy.claude.com/) and Introduction to Model Context Protocol cover the same agent and tool-use ideas from the Claude side, and a short blog post on each course is an easy way to show you finished it. These are completion badges, not the Claude Certified Architect credential (see the next section).

## Certifications that extend this plan

LCAE comes first. These build on what the plan teaches. Prices are USD list prices seen in December 2026; confirm at checkout, since vendors change them.

| Certification | Extends | Cost | Format |
|---|---|---|---|
| [GitHub Foundations (GH-900)](https://learn.microsoft.com/en-us/credentials/certifications/github-foundations) | The git track and the SDLC guide | $99 | About 100 minutes, 700 to pass, closed-book; a free voucher comes with the GitHub Student Developer Pack |
| [GitHub Actions (GH-200)](https://learn.microsoft.com/credentials/certifications/github-actions) | Week 3 deployment: CI/CD workflows | $99 | 100 minutes, about 70 questions, 700 to pass; intermediate level |
| [PCEP](https://pythoninstitute.org/pcep) | Pythonic Essentials and the labs | About $59 to $69 | 30 questions, 40 minutes, 70% to pass |
| [PCAP](https://pythoninstitute.org/pcap) | Python depth: modules, exceptions, OOP, I/O, testing | About $295 ($325 through Pearson VUE) | 42 questions, 65 minutes, 72% to pass; valid 5 years |
| [AWS Certified AI Practitioner](https://aws.amazon.com/certification/certified-ai-practitioner) | AI, ML and generative AI breadth beyond LangChain | $100 | 65 questions, 90 minutes; no coding |
| [Azure AI Fundamentals (AI-901)](https://learn.microsoft.com/certifications/azure-ai-fundamentals) | The same breadth, Microsoft flavour | About $99 (AI-900's price; confirm for AI-901) | AI-901 replaced AI-900 on June 30, 2026, so avoid old AI-900 study material |
| [Claude Certified Architect, Foundations](https://anthropic-partners.skilljar.com/page/faq-certifications) | Building agents with Claude | $125 | 60 questions, 120 minutes; may require working at a Claude Partner Network organization, so read the FAQ first. Interview question to ask: "Are you part of the Claude Partner Network, and would that make me eligible for the Claude Certified Architect exam?" |

How to pick:

- **Closest to LCAE in price and most aligned with this plan:** GH-900 and GH-200, both $99. They cover the git track and the deploy domain's CI/CD side.
- **Python:** PCEP is the cheap entry point. PCAP is the credible Python credential, but it costs about three times LCAE. Nothing near $99 matches its depth.
- **AI breadth:** the AWS AI Practitioner at $100 is the nearest in price.
- **Order:** one at a time, LCAE first. The Nebius exams (see above) cost $1 while the early-bird offer lasts and can slot in anywhere.

## Exam day checklist

- Register early; reschedule not within 48 hours of start
- Join 15+ minutes early (10+ minutes late = no-show)
- ID matches sign-up name; clear table; phone as second camera; webcam for 360-degree room scan
- Log into LangSmith when the org invite arrives (about 2 hours before); if "no longer available", log out of SSO and use email or Google
- No breaks, no notes, no web search; only the four allowed sites
- One free resit is included; request the code through the Talview ticket

## Open questions to check

- The KB article says five free foundation courses; the exam page lists six. The guide names slightly different course titles (e.g. "Building Reliable Agents", "LangSmith Deployment Foundations") than the bundle. Treat the bundle as the working list and confirm against the PDF.
- The guide does not say Python vs JS; the foundation course is Python.
- Question style is unpublished, so the practice exam is the best preview.
