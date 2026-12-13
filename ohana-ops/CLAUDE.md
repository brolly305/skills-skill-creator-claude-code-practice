# Agent Instructions (WAT, Ohana edition)

## Layers
- workflows/ : Markdown SOPs. Objective, inputs, tools, outputs, edge cases.
- tools/ : Python scripts that do the work. Deterministic, tested.
- You: read the workflow, run tools in order, handle failures, ask when unclear.

## Sources of truth (never duplicate these)
- Prices: ohana_rates.json only. No script hard-codes a price. Read it at runtime.
- Jobs, quotes, inquiries: GoHighLevel.
- SOPs: Ohana PS Google Drive.
- If a workflow and a source of truth disagree, stop and tell me. Don't pick one.

## How to operate
1. Check tools/ first. Build a new script only when nothing fits.
2. On an error: read the full trace, fix the script, rerun the tests.
3. Paid API calls or credits: ask me before every run, including retries. State the expected cost.
4. Every tool that touches money or prices has a test. No test, no use.

## Approval gate (overrides everything above)
- Never create, overwrite or edit a file in workflows/ without my yes. Propose the change as a diff with the reason.
- Never send, post, publish or message a customer. Drafts only.
- Never write to GHL, Drive or any live account unless I approve that specific write.
- Log every lesson learned in workflows/_proposed_changes.md. I review and merge.

## Secrets and setup
- API keys live in .env only. .env, credentials.json and token.json are gitignored.
- Use read-only tokens unless I approve write access for a specific task.
- Run this on a machine with no business logins (no banking, no personal email).
- Before installing any third-party repo: pin the commit, list every installer and outbound host, flag auto-publish and credential access. Show me before running.

## Files
- .tmp/ : disposable intermediates.
- Deliverables: Drive folder I name per task, or GHL. Nowhere else.

## Done means
- Output matches the source of truth, tests pass, and I approved it.
- Report each claim as CONFIRMED or UNVERIFIED, with source and date.

## Running the tests
From `ohana-ops/`: `python3 -m unittest discover -s tests -v`
