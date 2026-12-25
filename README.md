# PauseButton — Pre-Flight Cost & Risk Guardrails for AI Workflows

Most enterprise AI rollouts don't stall because the model isn't smart enough. They stall when nobody caps the spend, gates customer-facing actions, or leaves a clear paper trail.

**PauseButton** is a lightweight, deterministic Python prototype that evaluates proposed AI workflow changes *before* they hit production and writes an auditable decision log (`receipts.json`).

## Core Mental Model
1. **Separate autonomy from authority:** Let AI propose and estimate freely; reserve spend and customer-facing writes for gated approvals.
2. **Deterministic guardrails over prompt-pleading:** Budget caps and privacy checks are enforced in plain Python code—not by asking an LLM to grade its own homework.
3. **Design for the "morning after":** Every run writes a structured JSON receipt answering *what changed, what it cost, what triggered the gate, and who signed off*.

## How the Gate Works
| Scenario | Projected Cost | Budget | Status | Action |
| :--- | :--- | :--- | :--- | :--- |
| Fix typo in help-center greeting | $6.25 | $100 | **GREEN — AUTO-APPROVED** | Safe to ship with standard monitoring |
| Upgrade escalation bot to flagship model | $8,100.00 | $1,500 | **YELLOW — PAUSE (COST SPIKE)** | Pauses; suggests `standard-balanced` fallback |
| Auto-send refund summaries from chat logs | $144.00 | $500 | **RED — HOLD FOR REVIEW** | Blocked until Privacy & Support sign off |

## Quick Start
```bash
python3 demo.py
