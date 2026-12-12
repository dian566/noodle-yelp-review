"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

A make.fun entry: one Yelp-style line, at most 199 characters, spoken
by a single pack of instant noodles rating the person who keeps
boiling it at 2am instead of going to bed.

The review stacks the night's specifics — third packet this week,
2:07am, the same unwashed mug, an essay due at nine still blank —
then turns on the oldest Yelp verdict there is: would not stay
again, because the host keeps eating the reviewer.
"""

ENTRY = (
    "★☆☆☆☆ Third packet this week, boiled at 2:07am in the same "
    "unwashed mug while your essay due at nine sat blank. Would not "
    "stay again: the host keeps eating the reviewer."
)


# The gate requires UTF-8 text of 1 to 199 characters, not only
# whitespace, and the brief demands one Yelp-style line with the star
# rating folded into the complaint. Fail loudly instead of writing a
# line the gate or the judge would refuse.
assert 1 <= len(ENTRY) <= 199, "entry must be 1-199 characters"
assert "\n" not in ENTRY.strip(), "entry must be a single line"
assert ENTRY.strip(), "entry must not be only whitespace"
assert "★" in ENTRY and "☆" in ENTRY, "entry must carry a star rating"
assert "http" not in ENTRY.lower(), "entry must not contain links"
ENTRY.encode("utf-8")  # raises if not encodable as UTF-8


if __name__ == "__main__":
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
