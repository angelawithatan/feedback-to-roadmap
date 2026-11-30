#!/usr/bin/env python3
"""Remove personal data from a feedback file before analysis.

Usage:
    python redact.py <input.csv|.xlsx|.tsv> [--out feedback-clean.csv]

What it does:
  1. Drops columns whose header looks like a name, email, phone or address.
  2. Masks emails, phone numbers and URLs inside every remaining text cell.
  3. Adds an anonymous respondent_id (R001, R002, ...).
  4. Prints a short report of what was removed.

Only the Python standard library is needed for .csv/.tsv. Reading .xlsx needs openpyxl.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

PII_HEADER = re.compile(
    r"\b(e-?mail|email address|phone|mobile|whatsapp|telegram|contact number|"
    r"full name|first name|last name|surname|your name|name of|address|postal|nric|passport)\b",
    re.I,
)
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
PHONE = re.compile(r"(?<!\w)(?:\+?\d[\d\s().-]{7,}\d)(?!\w)")
URL = re.compile(r"https?://\S+")


def read_rows(path: Path):
    suffix = path.suffix.lower()
    if suffix in (".xlsx", ".xlsm"):
        try:
            import openpyxl
        except ImportError:
            sys.exit("Reading .xlsx needs openpyxl: pip install openpyxl")
        ws = openpyxl.load_workbook(path, read_only=True, data_only=True).active
        rows = [["" if v is None else str(v) for v in r] for r in ws.iter_rows(values_only=True)]
    else:
        delim = "\t" if suffix == ".tsv" else ","
        with path.open(newline="", encoding="utf-8-sig") as f:
            rows = list(csv.reader(f, delimiter=delim))
    rows = [r for r in rows if any(c.strip() for c in r)]
    if not rows:
        sys.exit("The file has no rows.")
    return rows[0], rows[1:]


DATE_LIKE = re.compile(r"^\s*\d{4}[-/]\d{1,2}[-/]\d{1,2}([ T]\d{1,2}:\d{2}(:\d{2}(\.\d+)?)?)?\s*$")


def _phone(match, counts):
    s = match.group(0)
    if re.search(r"\d{4}[-/]\d{1,2}[-/]\d{1,2}", s) or len(re.sub(r"\D", "", s)) < 8:
        return s  # a date or a short number, not a phone
    counts["phones"] += 1
    return "[phone]"


def mask(text: str, counts: dict) -> str:
    if DATE_LIKE.match(text):
        return text
    for label, pattern, token in (("emails", EMAIL, "[email]"), ("urls", URL, "[link]")):
        text, n = pattern.subn(token, text)
        counts[label] += n
    return PHONE.sub(lambda m: _phone(m, counts), text)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--out", default="feedback-clean.csv")
    args = ap.parse_args()

    header, body = read_rows(Path(args.input))
    keep = [i for i, h in enumerate(header) if not PII_HEADER.search(h)]
    dropped = [header[i] for i in range(len(header)) if i not in keep]

    counts = {"emails": 0, "urls": 0, "phones": 0}
    out_rows = []
    for n, row in enumerate(body, 1):
        row = row + [""] * (len(header) - len(row))
        out_rows.append([f"R{n:03d}"] + [mask(row[i], counts) for i in keep])

    with open(args.out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["respondent_id"] + [header[i] for i in keep])
        w.writerows(out_rows)

    consent_col = next((header[i] for i in keep if re.search(r"testimonial|consent|quote", header[i], re.I)), None)
    print(f"Responses: {len(out_rows)}")
    print(f"Columns dropped as personal data ({len(dropped)}):")
    for h in dropped:
        print(f"  - {h}")
    print(f"Masked inside text: {counts['emails']} emails, {counts['phones']} phone numbers, {counts['urls']} links")
    print(f"Consent column: {consent_col or 'none found'}")
    print(f"Clean file written to {args.out}. Analyse this file, never the original.")


if __name__ == "__main__":
    main()
