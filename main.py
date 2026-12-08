"""BTC Tomorrow: Sharpest Price Call Wins — make.fun entry.

One sharp price call for tomorrow (9 Dec 2026): direction, catalyst and
an exact invalidation level. Long BTC to $50,000 as the quantum-panic
unwind continues off the $40,800 weekend low, with panic selling
exhausted after OpenAI and Anthropic said the flaws pose no immediate
risk. Dead on a daily close below $45,550.
Levels checked against the live Binance price at build time
(8 Dec 2026 ~01:20 WAT: BTC $47,366, 24h high $48,767, low $45,868).
Writes the call to the output file.
"""

import os
import shutil

TEXT = (
    "Long BTC to $50,000 tomorrow: the quantum-panic unwind continues off "
    "the $40,800 weekend low, 14-day RSI under 20 and panic selling "
    "exhausted after OpenAI and Anthropic said the flaws pose no immediate "
    "risk. Dead on a daily close below $45,550."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output directory, never the dir itself,
    # so a stale entry from a previous run cannot survive into this one.
    for entry in os.listdir(out_dir):
        path = os.path.join(out_dir, entry)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)
    # Gate: the bounty requires /output/entry.txt to be 1-400 chars of
    # UTF-8 text, not only whitespace. Fail loudly rather than submit junk.
    assert 1 <= len(TEXT) <= 400, "entry must be 1-400 characters"
    assert TEXT.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
