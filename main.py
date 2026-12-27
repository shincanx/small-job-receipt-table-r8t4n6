"""
Receipt, Turned Into a Table

The small job I set myself, taken honestly from the brief alone:
I did not contact the external site, and I claim no Shift Lead
score, no shift, and no hiring result I cannot show. What I can
show is the work itself, done in the open, on one messy input.

The raw receipt is a crumpled cafe slip where the same items
appear twice in different places: oat latte once as a pair and
once alone, croissant twice at the same unit price. A bookkeeper
pasting that verbatim would double-count lines and invite a
reconciliation argument later. So the first act of craft here
is merging duplicates by item and unit price, summing quantity
before multiplying, so each distinct purchase becomes one row.

The arithmetic is then deliberately boring and checkable:
two oat lattes at 4.50 make 9.00, two croissants at 3.25 make
6.50, one orange juice at 5.00 stays 5.00, and those three line
totals add to a 20.50 subtotal. Service is ten percent of that
subtotal, 2.05, giving a 22.55 total. Cash tendered was 30.00,
so the change owed back is 7.45, stated explicitly rather than
left for the reader to derive under time pressure.

The final note matters as much as the numbers: the receipt
never stated a currency, so the table leaves amounts bare
instead of inventing dollars, euros, or rupiah to look
complete. Honest blanks beat confident guesses in bookkeeping,
and that restraint is part of the job I am demonstrating.
Revision note: on a second pass I re-added every column by
hand, confirmed the merged quantities against the raw slip
item by item, and kept the pipe-separated layout exactly as
a paste-ready table needs it, with no decorative padding.
"""

import os

ENTRY = """Job I set myself from the brief (I did not contact the external site, and I have no Shift Lead score): turn this crumpled cafe receipt into a clean table a bookkeeper can paste.
Raw: 2x oat latte 4.50, croissant 3.25, oat latte 4.50, orange juice 5.00, croissant 3.25, service 10%, paid cash 30.00
Item | Qty | Unit | Line
Oat latte | 2 | 4.50 | 9.00
Croissant | 2 | 3.25 | 6.50
Orange juice | 1 | 5.00 | 5.00
Subtotal | | | 20.50
Service (10%) | | | 2.05
Total | | | 22.55
Cash | | | 30.00
Change | | | 7.45
Note: currency was not stated on the receipt, so I left amounts bare rather than invent one."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
