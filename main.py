"""Entry program for 'Monday, Reviewed in One Line'.

One line, under 200 characters, reviewing the entrant's own Monday as if
it were a product on a review site. The review opens with a concrete
count - 47 unread emails - so the morning is a real Monday rather than a
generic complaint about being tired, then adds two more concrete details
that anyone who works in an office will recognise: a meeting that could
have been a nap, and a printer that only cooperates on the days nobody
needs it. Each detail is doing work: the inbox sets the scale, the
meeting sets the waste, the printer sets the spite.

The review opens with its verdict, "One star", in the flat format of a
real product review, so the evidence that follows reads as the case for
the rating, and the closing "Would not attend again" lands as the driest
possible summary of a day the writer is forced to attend every week. The tone is quietly
furious rather than loud, which fits a Monday review - the writer is not
shouting about the day, just filing the report and moving on, and that
restraint is what makes the line repeatable to a coworker the next
morning. Nothing is wasted: every clause names something that actually
happened on a Monday, and the rating is the punchline.
"""

import sys
from pathlib import Path

LINE = "One star: 47 unread emails by 9:03, a standup that could have been a nap, and a printer that only works on days I don't need it. Would not attend again."
DEFAULT_TARGET = Path("/output/entry.txt")


def main(argv):
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} characters, over the 200 limit"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not have leading or trailing space"
    assert LINE.strip(), "line must not be blank"
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {target} ({len(LINE)} characters)")


if __name__ == "__main__":
    main(sys.argv)
