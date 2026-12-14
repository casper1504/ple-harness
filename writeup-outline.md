# Kaggle Writeup outline (≤2,000 words)

At the very top: GitHub repo URL + 40-character commit SHA (`git rev-parse HEAD`).
Under **Project Links** on Kaggle: the repo URL, with the SHA at the start of the writeup.
Media Gallery: 1 cover image + 3 figures.

## Required figures

1. **Architecture diagram** — evaluator → serve.py (WebSocket) → planner / worker / verifier
   → task container tools (bash, read_file, write_file, MCP). Show the verification
   loop and the time-budget gates.
2. **Score-vs-cost plot** — x = cost per task (or model tokens), y = dev score.
   Plot our runs (30 min/task local, Gemini 3.5 Flash-Lite) and published baselines
   (Opus 5.5 ~50.6% at ~$17/task, ~63 min/task). Discuss the Pareto frontier.
3. **Dev-set failure breakdown** — 29 dev tasks, grouped by failure mode
   (hard-constraint violation, wrong path/format, context overflow, time cap,
   model error). Show which domain skills separated passes from failures.

## Sections (match the 100-point rubric)

### 1. Insight and failure analysis (25 pts)
- What we learned from the 29 dev tasks; concrete failure taxonomy from figure 3.
- Why a hard-constraint failure caps an item at 0.4 (`s = 0.4p + 0.6 G O'`).
- Honest account of what the 30-minute local cap cost us.

### 2. Engineering reasoning (25 pts)
- Walk through ONE concrete dev task: how the agent read CAD/PDF/xlsx files,
  what it computed, where its reasoning held up, where it took shortcuts.
- Compare the trajectory against a licensed engineer's workflow.

### 3. Cross-model generalization (15 pts)
- Local dev used `gemini/gemini-3.5-flash-lite` (Google AI Pro key); submission uses
  a sponsored `google-cloud/*` model. Explain what we expect to transfer and
  why the harness is model-agnostic (OpenAI Chat Completions + tool calls only).
- Note Google's finding: model choice dominates score, harness choice mainly
  affects cost.

### 4. Efficiency and scaling (20 pts)
- `LOCAL_BUDGET_SEC` cap: 30 min/task locally (~14.5 h for 29 tasks), 60 min at
  submission; measured score-vs-cost in figure 2.
- Verification loops are the main cost; explain the trade-off and how to scale
  to the hidden set (3 runs/task, 2 CPU / 4 GB containers).

### 5. Clarity and figures (15 pts)
- Architecture diagram, score-vs-cost plot, failure breakdown; clean captions,
  reproducible commands (`eval/run.py --tasks ... --trials 1`).

## Fair-play reminders for the writeup
- No test-task prompts/files, no graders inspected, no task-ID branching.
- Do not claim dev scores from the official judge — organizers re-score artifacts.
- Code license Apache-2.0; writeup CC BY 4.0.
