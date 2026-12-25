from datetime import datetime, timezone
import json
from pathlib import Path


def check_change(change: dict) -> dict:
    monthly_cost = round(
        (change["monthly_requests"] * change["tokens_per_request"] / 1000)
        * change["cost_per_1k_tokens"],
        2,
    )
    over_budget = monthly_cost > change["monthly_budget"]
    needs_privacy_signoff = change["touches_customer_data"] and not change["privacy_reviewed"]

    if needs_privacy_signoff:
        status = "RED — HOLD FOR REVIEW"
        next_step = "Block launch until Privacy & Support Lead sign off."
    elif over_budget:
        status = "YELLOW — PAUSE (COST SPIKE)"
        next_step = f"Ask human reviewer: approve ${monthly_cost} or switch to {change['fallback_model']}."
    else:
        status = "GREEN — AUTO-APPROVED"
        next_step = "Safe to ship with standard monitoring."

    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "name": change["name"],
        "estimated_monthly_cost_usd": monthly_cost,
        "monthly_budget_usd": change["monthly_budget"],
        "status": status,
        "recommended_next_step": next_step,
        "approved_by": None if status != "GREEN — AUTO-APPROVED" else "auto-policy",
    }


def main() -> None:
    scenarios = [
        {
            "name": "Fix typo in help-center greeting",
            "monthly_requests": 50000,
            "tokens_per_request": 250,
            "cost_per_1k_tokens": 0.0005,
            "monthly_budget": 100,
            "fallback_model": "standard-fast",
            "touches_customer_data": False,
            "privacy_reviewed": True,
        },
        {
            "name": "Upgrade escalation bot to flagship model",
            "monthly_requests": 300000,
            "tokens_per_request": 1800,
            "cost_per_1k_tokens": 0.015,
            "monthly_budget": 1500,
            "fallback_model": "standard-balanced",
            "touches_customer_data": False,
            "privacy_reviewed": True,
        },
        {
            "name": "Auto-send refund summaries from chat logs",
            "monthly_requests": 80000,
            "tokens_per_request": 900,
            "cost_per_1k_tokens": 0.002,
            "monthly_budget": 500,
            "fallback_model": "standard-balanced",
            "touches_customer_data": True,
            "privacy_reviewed": False,
        },
    ]

    receipts = [check_change(item) for item in scenarios]
    for r in receipts:
        print(f"{r['name']} -> {r['status']} (${r['estimated_monthly_cost_usd']} / ${r['monthly_budget_usd']})")
        print(f"   Next step: {r['recommended_next_step']}\n")

    Path("receipts.json").write_text(json.dumps(receipts, indent=2), encoding="utf-8")
    print("Saved receipt log to receipts.json")


if __name__ == "__main__":
    main()