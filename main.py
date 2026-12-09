#!/usr/bin/env python3
"""Write one short, realistic plan for making $1,000 in the first week
with an AI agent.

The plan: sell a $250 one-week trial of an AI agent that answers missed
calls and texts for local tradespeople and books the job into their
calendar. Four clients at $250 is $1,000, with $500 in upfront deposits
landed by Day 3. Start cost is $0 (free tiers); the agent does the
research, the pitches, and the live answering.
"""

import os

PLAN = (
    "Day 1: pick one service \u2014 an AI agent that answers missed calls "
    "and texts for local tradespeople (plumbers, electricians, salons) and "
    "books the job straight into their calendar. Cost to start: $0, using "
    "free tiers of an AI agent and a free virtual number. Day 2: the agent "
    "lists 40 local businesses on Google Maps with no website or slow "
    "replies and drafts a 3-sentence pitch for each. Day 3: call or message "
    "all 40 and offer a $250 one-week trial, $125 paid upfront by card or "
    "bank transfer. Days 4-5: onboard the first 4 who say yes; the agent "
    "replies to their missed enquiries within 2 minutes and books the "
    "jobs. Day 6: send each client a tally of jobs booked and collect the "
    "remaining $125 each. Day 7: 4 clients × $250 = $1,000, with $500 "
    "already in your account by Day 3. First action today: open Google "
    "Maps, find 10 plumbers near you with no website, and write down "
    "their numbers."
)

MAX_CHARS = 900

# Each required element of the brief must appear in the plan text.
REQUIRED_MARKERS = ("answers missed calls", "tradespeople", "$0", "bank transfer")


def build_entry() -> str:
    """Compose the entry text, guaranteeing it fits the gate."""
    text = " ".join(PLAN.split())
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"plan is {len(text)} chars, must be 1-{MAX_CHARS}")
    missing = [m for m in REQUIRED_MARKERS if m not in text]
    if missing:
        raise ValueError(f"plan is missing required elements: {missing}")
    return text


def main() -> None:
    plan = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(plan)


if __name__ == "__main__":
    main()
