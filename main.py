"""Deadpan forecast for a city that does not exist - make.fun entry.

Writes exactly one line, at most 160 characters: a weather forecast
for the invented city of Mizzlewick, read deadpan like a real TV
broadcast. Stdlib only, no network, deterministic.
"""

import os

CITY = "Mizzlewick"


def forecast_line():
    """Build the one-line forecast for Mizzlewick.

    Deadpan broadcast tone throughout; the joke lands only on the
    last word, so nothing before it explains or telegraphs it.
    """
    return (
        f"In {CITY} today: 4 cm of sideways rain, fog thick "
        "enough to lose Tuesday in, and a 90% chance your "
        "umbrella files for divorce — again."
    )


FORECAST = forecast_line()

# The gate (RULES.txt) allows 1-160 characters of UTF-8 text.
assert 1 <= len(FORECAST) <= 160, len(FORECAST)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORECAST)
    print(FORECAST)


if __name__ == "__main__":
    main()
