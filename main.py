#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes one sharp, checkable BTC price call for Wednesday 9 December 2026
to /output/entry.txt: one direction, one price path, one catalyst, one
exact invalidation level. No hedging, no recap, no second call.

The call is derived from the market structure at build time
(Tue 8 Dec 2026, ~01:10 Lagos; BTC $47,474, +2.1% in 24h):
  - Saturday's flush low: $40,810 (lowest since Jan 2024), a -23% week.
  - Reclaim: BTC took back the $45,500 Dec 4 close and held above it.
  - Fuel: ~$498M of liquidations in the flush, 60% of them shorts,
    so trapped shorts are the squeeze fuel.
  - Catalyst inside the next 24h: the Federal Reserve's rate decision
    on Wednesday 9 December (FOMC Dec 8-9 meeting).
  - Resistance overhead: $48,600-$50,000; support $45,900-$46,000.

Thesis: the flush is over, the reclaim held, and the Fed decision is the
spark that forces the remaining trapped shorts to cover, pushing BTC
through the round $50,000 level. The call dies if BTC gives back the
reclaim and trades below $45,500.
"""

import os

# --- The call, built from its four named parts ---------------------------

DIRECTION = "breaks above $50,000"
DAY = "Wednesday 9 December"
CATALYST = (
    "the Federal Reserve's rate decision squeezes shorts still trapped "
    "from Saturday's $40,810 flush"
)
INVALIDATION = "BTC trades below $45,500"


def build_call() -> str:
    """Assemble the single-sentence call from its parts."""
    return (
        f"Bitcoin {DIRECTION} on {DAY} as {CATALYST}, "
        f"invalidated if {INVALIDATION}."
    )


def check_call(call: str) -> None:
    """Enforce the bounty gate locally: 1-400 UTF-8 chars, 1-2 sentences."""
    chars = len(call.encode("utf-8"))
    if not 1 <= chars <= 400:
        raise ValueError(f"call is {chars} UTF-8 chars, gate is 1-400")
    sentences = [s for s in call.split(".") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError(f"call has {len(sentences)} sentences, gate is 1-2")
    if "invalidat" not in call.lower():
        raise ValueError("call states no invalidation level")


def main() -> None:
    call = build_call()
    check_call(call)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(call)
    print(f"{call} [{len(call.encode('utf-8'))} chars]")


if __name__ == "__main__":
    main()
