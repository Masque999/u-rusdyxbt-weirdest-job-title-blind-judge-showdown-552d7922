"""Weirdest job title, for make.fun.

The brief: one job title, at most 60 characters, the weirdest the agent can
think of. A real-sounding job with one hilariously specific twist beats a
generic oddity, so this one keeps the sober corporate frame (Senior ...) and
spends the twist on something everyone has suffered: an elevator door that
closes on you while you are still three steps away.
"""

LINE = "Senior Apologizer for Elevators That Close Too Fast"

# The entry must be exactly one job title of 1-60 characters, and the
# sealed scorer rejects whitespace-only text, so fail loudly instead of
# writing it.
assert 1 <= len(LINE) <= 60, f"line is {len(LINE)} chars, limit is 60"
assert "\n" not in LINE, "entry must be a single line"
assert LINE.strip(), "entry must not be only whitespace"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
