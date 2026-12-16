"""Write the reconciliation-audit formula guide to /output/entry.txt.

One paste in F2 audits expected IDs+amounts (A:B) against received
IDs+amounts (C:D): every ID is flagged MISSING, UNEXPECTED, DUPLICATE,
AMOUNT DIFF or OK with its signed amount difference. The same formula
runs in Google Sheets and Excel 365 (LET/VSTACK/UNIQUE/FILTER/MAP).
"""

import os

LINES = [
    "ONE-PASTE RECONCILIATION AUDIT (Sheets+Excel 365)",
    "Expected ID+amount A:B, received C:D, header row 1. Paste F2:",
    '=LET(v,VSTACK(A2:A,C2:C),i,UNIQUE(FILTER(v,v<>"")),MAP(i,LAMBDA(x,'
    'LET(e,COUNTIF(A2:A,x),r,COUNTIF(C2:C,x),'
    'd,SUMIF(C2:C,x,D2:D)-SUMIF(A2:A,x,B2:B),'
    'x&" "&IF(r=0,"MISSING",IF(e=0,"UNEXPECTED",'
    'IF(e+r>2,"DUPLICATE",IF(d<>0,"AMOUNT DIFF","OK"))))'
    '&" "&TEXT(d,"+0.##;-0.##;0")))))',
    "Example A:B | C:D received -> F",
    "INV-1 100 | INV-1 90 -> INV-1 AMOUNT DIFF -10",
    "INV-2 50 | INV-3 70 -> INV-2 MISSING -50",
    "INV-3 70 | INV-3 70 -> INV-3 DUPLICATE +70",
    "INV-4 20 | INV-4 20 -> INV-4 OK 0",
    "- | INV-5 30 -> INV-5 UNEXPECTED +30",
    "When to use: month-end invoice/payment/stock reconciliation "
    "— replaces VLOOKUP+COUNTIF+SUMIF helper columns; chase only non-OK lines.",
    "Error checklist:",
    "• #NAME? old version: needs Excel 365/current Sheets. #SPILL!: clear F below F2.",
    "• Text amounts ignored by SUMIF fake diffs: B/D numeric; trim ID spaces.",
    "• Blanks skipped; header row 1 only; open ranges cover new rows.",
]


def main() -> None:
    text = "\n".join(LINES) + "\n"
    assert 1 <= len(text) <= 1000, len(text)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
