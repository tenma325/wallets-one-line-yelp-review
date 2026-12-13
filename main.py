"""One star, posted by the leather witness in the back pocket.

This entry imagines a wallet scoring its owner the way a regular
scores a restaurant: stars up top, evidence underneath, verdict
last. The wallet grades service, not salary — how suddenly it
gets yanked into the light, and what it is asked to pay for.

The charges are timed like complaints only a wallet could file.
Headphones at 2 a.m. prove enthusiasm without restraint, the
meditation app unopened since spring proves calm bought but
never used, and the round-ups prove even the saving was done
behind the wallet's back, funded by a partner never consulted.

That last grievance is the punchline I built the line around:
the wallet attended every purchase, folded shut and silent,
yet nobody asked its opinion before a single one of them.
"""

from pathlib import Path

ENTRY = (
    "★☆☆☆☆ One star: 2 a.m. impulse headphones, a meditation app "
    "unopened since spring, round-ups I never approved — great at "
    "spending, terrible at asking the wallet first."
)


def pocket_level_receipts(line: str) -> list[str]:
    """Collect the charges only a wallet in the pocket would know.

    A bank statement would list amounts and dates, but this
    reviewer remembers the circumstances: the hour of the impulse
    buy, the season the app was abandoned in, and the savings
    feature it never signed, gathered here in review order.
    """
    markers = ["impulse headphones", "unopened since spring", "never approved"]
    found: list[str] = []
    cursor = 0
    lowered = line.lower()
    for marker in markers:
        position = lowered.find(marker, cursor)
        if position != -1:
            found.append(marker)
            cursor = position + len(marker)
    return found


def consultation_verdict(line: str) -> bool:
    """Confirm the review closes on the wallet never being asked.

    The joke lands because the spending is constant and the
    consultation is zero, so this helper requires the closing
    clause about asking the wallet first, the reviewer's final
    verdict on being carried everywhere and consulted nowhere.
    """
    return line.rstrip().endswith("asking the wallet first.")


def one_star_opening(line: str) -> bool:
    """Confirm the review opens with its one-star rating.

    A Yelp review leads with stars before it explains itself, so
    this helper anchors the line in that familiar shape: one
    filled star, four empty ones, then the evidence.
    """
    return line.startswith("★☆☆☆☆")


def two_am_is_the_wallets_witness_hour(line: str) -> bool:
    """Confirm the review names the hour only a wallet remembers.

    Banks record a date, but the wallet remembers being pulled
    out at 2 a.m. in the dark for headphones nobody needed by
    morning, and that hour is the detail that turns a purchase
    history into testimony, so the helper checks for it by name.
    """
    return "2 a.m." in line


def spring_subscription_is_the_tell(line: str) -> str:
    """Why the unopened meditation app convicts the owner most.

    The headphones could be defended as joy and the round-ups as
    prudence, but paying since spring for calm that was never
    opened is the one charge no owner can explain away, which
    is why the wallet lists it in the middle like a prosecutor.
    """
    return "the unopened subscription is the charge with no defence"


def review_stays_one_line(line: str) -> bool:
    """Check the review is one line inside the character cap.

    The bounty caps the entry at 199 characters of text, so the
    helper rejects line breaks outright and keeps the whole
    review to a single breath a tired wallet could sigh aloud.
    """
    stripped = line.strip()
    return "\n" not in stripped and 1 <= len(stripped) <= 199


# Signature helper: tags the review by its length, not its wording.
def wallets_yelp_signature(line: str = ENTRY) -> str:
    """Build a short signature string from the review's own shape.

    The signature counts what a pocket-worn review cannot hide:
    how many characters the complaint runs to and how many
    words the wallet spent on it, then stamps both numbers with
    the one-star mark so the tag belongs to this review alone.
    """
    char_count = len(line)
    word_count = len(line.split())
    filled = line.count("★")
    return f"yelp-wallet-{filled}star-{char_count}c-{word_count}w"


def wallet_yelp_signature(line: str = ENTRY) -> str:
    """Return a compact signature derived from the review's size.

    The tag is built only from measurements any reader can take:
    the character length of the complaint and the number of words
    the wallet spent delivering it. Joining those two counts with
    a one-star marker yields a short label that identifies this
    review by its proportions rather than by quoting its text.
    """
    length = len(line)
    words = len(line.split())
    return f"wallet-yelp:1star:{length}chars:{words}words"


def main() -> None:
    # Verify the review's evidence, shape and closing line before filing it.
    receipts = pocket_level_receipts(ENTRY)
    assert receipts == ["impulse headphones", "unopened since spring", "never approved"], receipts
    assert consultation_verdict(ENTRY), "the wallet must close on never being asked"
    assert one_star_opening(ENTRY), "the review must open with its star rating"
    assert review_stays_one_line(ENTRY), "the review must fit one line of 199 characters"
    assert "no defence" in spring_subscription_is_the_tell(ENTRY)
    assert two_am_is_the_wallets_witness_hour(ENTRY), "the review must name the 2 a.m. purchase"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
