# LCAE Exam Guide Notes

Source: official exam guide PDF (https://pub-dffa5f25c09c49488e245c43fcd4d0b5.r2.dev/exam_guide.pdf). These are notes from reading it, not a copy. Drop the PDF itself into this folder as `exam_guide.pdf`.

## Format

- 40 multiple choice, 120 minutes, 28 to pass, English only, valid 24 months, $99
- Solo, proctored (Talview), semi-open-book
- 4 sections x 10 questions = 25% each, built around the Agent Development Lifecycle (ADLC)
- Results within 72 hours; certificate via Accredible
- One free resit included (request via support ticket); more resits cost full fee

## Domains and focus areas

| Domain | Focus areas | Courses |
|---|---|---|
| Build | `create_agent` vs `deepagents`, middleware, context engineering for long-running agents, AGENTS.md and SKILL.md, sandboxing | LangChain Foundations, Deep Agents Foundations |
| Test | Code-based evaluators vs LLM-as-judge, online vs offline evaluators, running and reading experiments, evaluator alignment, adding examples to a dataset, avoiding overfitting | Building Reliable Agents |
| Deploy | LangSmith Deployment terms (graph, deployment, revision, assistant, thread, run), multi-region serving, secret handling, authn vs authz, storage durability | LangSmith Deployment Foundations, Building and Deploying Managed Agents |
| Monitor | Reading traces, grouping traces into threads, cost attribution, user sentiment, Online Evals vs Insights, alerting | Monitoring Production Agents |

No sub-weights are published beyond 10 questions per domain.

## Open-book rules

- Allowed: smith.langchain.com, docs.langchain.com, references.langchain.com, academy.langchain.com
- Not allowed: web search, AI tools (including the docs.langchain.com AI helper), browser agents, second screens, outside communication
- No notes or scrap paper. No breaks; the clock does not pause.
- Implication: speed at finding things in the docs matters more than memorizing flags.

## Logistics

- Join 15+ minutes early; more than 10 minutes late = no-show (full-cost reschedule)
- Cancel or reschedule not within 48 hours of start
- LangSmith org invite arrives about 2 hours before the exam; if "no longer available", log out of any SSO org and sign in with email or Google
- Webcam + phone as second camera + screen share; table and chair; 360-degree room scan
- ID must match sign-up name (passport, driver's licence, work ID, national ID)
- No devices within 2 m except one exam laptop/monitor, one phone camera, accessibility devices

## Not stated in the guide

- Sample questions or question style
- Python vs JS (the Academy prerequisite course is Python)
- LangGraph and "Agent Server" are not named; LangSmith Deployment is the named deployment product
