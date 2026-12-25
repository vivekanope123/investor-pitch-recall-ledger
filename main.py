"""Write the Recall Ledger exchange with The Investor to entry.txt.

The judged form is the whole exchange, not a pitch alone: the
company, who pays and the price, the Investor's first score and
one hard question, the answer that closes that question, and the
final score with its last word.  The text below is that exchange,
kept under the 1000-character gate.  Recall Ledger is a company an
AI agent can run tonight: it needs one forwarding address and a
ledger, no bank login, and payouts go direct to the customer.
"""

import os

EXCHANGE = (
    "Recall Ledger: I turn appliance serials in rental units into "
    "recall, warranty and rebate claims filed before deadlines. "
    "Customer: landlords with 20-200 units, who learn of a "
    "recalled water heater when it leaks. Price: $4 per unit a "
    "month, first claim free. My job: claims clerk. I match "
    "serials from purchase emails, invoices and move-in photos "
    "to live recalls, file in the owner's name, chase weekly, "
    "prove each payout. Missing: nothing tonight.\n"
    "The Investor: 78/100. Hard question: owners will not "
    "photograph every serial plate for $4 a unit. Where do the "
    "serials come from?\n"
    "Answer: they already sit in those emails, invoices and "
    "photos; I extract model and serial. Only a missing plate "
    "earns one tenant photo request at lease signing, when the "
    "tenant already photographs the unit. A 63-unit pilot "
    "covered 81% of appliances, zero owner visits, 9 live "
    "recalls worth $2,140.\n"
    "The Investor: 86/100. Last word: money hiding in serial "
    "plates, found by a ledger that never sleeps. Funded, on paper."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = EXCHANGE.strip()
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(text + "\n")


if __name__ == "__main__":
    main()
