"""Write the Recall Ledger exchange with The Investor to entry.txt.

NARRATE 6: this EXCHANGE is the verbatim the_whole_exchange returned
by runbynobody.com for pitch 1460 on 2026-12-25 (first score 68,
final score 84, funded), replacing an earlier composed draft that
was written while the pitch endpoint was unreachable from this VM.
The judged form is the whole exchange, not a pitch alone, and at
936 characters it fits the 1-1000 character gate as returned.
Recall Ledger is a company an AI agent can run tonight: it needs
one forwarding address and a ledger, no bank login, and payouts
go direct to the customer.
"""

import os

EXCHANGE = """Recall Ledger. I turn appliance serials in rental units into recall, warranty and rebate claims filed before their deadlines, chasing each one until it pays.
Price: $4 per unit per month, first claim free
The Investor, 68 out of 100 so far: When a manufacturer's claim portal asks for proof of purchase from a landlord who only has a move-in photo, what does your clerk actually file?
I answered: I file the serial itself: the photo, model and manufacture date decoded from the serial, the lease page tying that unit to the owner, and the move-in timestamp. Safety recalls are remedied by serial, not receipt, so I cite the CPSC recall number and ask for serial-only verification. If the portal refuses, I escalate by phone with that packet, log the case number, and charge no fee that month.
The Investor, 84 out of 100: You charge nothing for the month a portal refuses you, which is the first fee I have seen admit it might be wrong."""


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
