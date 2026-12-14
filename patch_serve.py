"""Make the official plan-verify sample usable with a local Gemini key.

The sample always sends `reasoning_effort`, which Google AI Studio's
OpenAI-compatible Gemini endpoint rejects. This makes the field optional.
Sponsored `google-cloud/*` models keep the original behaviour.
"""

import pathlib
import sys

path = pathlib.Path(sys.argv[1])
src = path.read_text()

anchor = 'CACHE_MARK = "claude" in MODEL.lower()'
addition = '''CACHE_MARK = "claude" in MODEL.lower()
# Gemini's AI Studio OpenAI-compatible endpoint rejects `reasoning_effort`;
# sponsored google-cloud/* models accept it. Override with the env var.
SEND_EFFORT = os.environ.get(
    "SEND_REASONING_EFFORT", "0" if MODEL.startswith("gemini/") else "1"
) == "1"'''
if anchor not in src:
    raise SystemExit("patch failed: CACHE_MARK anchor not found")
src = src.replace(anchor, addition, 1)

old = '''              tool_choice="none" if wrap_up else "auto",
              reasoning_effort=EFFORT,
              max_completion_tokens=MAX_OUTPUT_TOKENS,'''
new = '''              tool_choice="none" if wrap_up else "auto",
              max_completion_tokens=MAX_OUTPUT_TOKENS,
              **({"reasoning_effort": EFFORT} if SEND_EFFORT else {}),'''
if old not in src:
    raise SystemExit("patch failed: model-call anchor not found")
src = src.replace(old, new, 1)

# The runner gives every dev task a hard 6-hour maximum, but our harness may
# finish earlier. Cap it locally so all 29 tasks fit a Codespace's monthly
# quota. Set LOCAL_BUDGET_SEC=1200 in local.env for an even safer margin.
if "import time" not in src:
    src = src.replace("import os\nimport re", "import os\nimport re\nimport time", 1)
if "LOCAL_BUDGET_SEC" not in src:
    main_anchor = 'if __name__ == "__main__":\n  taskbridge.run(solve)'
    budget = '''# Local dev only: cap each task so the full dev set fits the free quota.
# The evaluator's own limit stays at 6 hours; this only makes us finish sooner.
LOCAL_BUDGET_SEC = int(os.environ.get("LOCAL_BUDGET_SEC", "1800"))


async def budgeted_solve(session):
  if session.deadline is not None:
    session.deadline = min(
        session.deadline, time.monotonic() + LOCAL_BUDGET_SEC
    )
  return await solve(session)


if __name__ == "__main__":
  taskbridge.run(budgeted_solve)'''
    if main_anchor not in src:
        raise SystemExit("patch failed: __main__ anchor not found")
    src = src.replace(main_anchor, budget, 1)

# A daily-quota 429 cannot be fixed by backoff (the reset is ~10 h away).
# Stop immediately with a clear log instead of burning the task budget.
quota_anchor = '''  if status == 400 and CONTEXT_FULL.search(str(exc)):
    return await shorten(session, messages)
  wait = next(waits, None)'''
quota_new = '''  if status == 400 and CONTEXT_FULL.search(str(exc)):
    return await shorten(session, messages)
  if status == 429 and re.search(r"per day|free tier|quota", str(exc), re.I):
    await session.log(
        "daily model quota exhausted; stopping (resets at midnight Pacific)"
    )
    return False
  wait = next(waits, None)'''
if quota_anchor not in src:
    raise SystemExit("patch failed: recover() anchor not found")
src = src.replace(quota_anchor, quota_new, 1)

path.write_text(src)
print(f"patched {path}")
