"""Send the submission email with the manuscript attached.

Credentials are read from a file OUTSIDE the repository, so nothing secret is
ever committed:

    D:\\ConferenceMaths\\..\\smtp-credentials.txt

with two lines:
    jzbannister@atbu.edu.ng
    <16-character Gmail app password>

An app password is created at https://myaccount.google.com/apppasswords and
requires 2-Step Verification to be on. It is not your Google password, it can be
revoked at any time, and it only works for mail.

Run:
    python send_submission.py            # sends
    python send_submission.py --dry-run  # prints what would be sent, sends nothing
"""
import os
import pathlib
import smtplib
import ssl
import sys
from email.message import EmailMessage

REPO = pathlib.Path(r"D:\ConferenceMaths")
ATTACHMENT = REPO / "paper.pdf"
LETTER = REPO / "submission-email.txt"
CREDENTIALS = pathlib.Path(r"D:\smtp-credentials.txt")

TO = "nmcmathsprog@gmail.com"

dry = "--dry-run" in sys.argv

if not ATTACHMENT.exists():
    sys.exit(f"missing attachment: {ATTACHMENT}")
if not LETTER.exists():
    sys.exit(f"missing letter: {LETTER}")

letter = LETTER.read_text(encoding="utf-8")

# The letter file carries a TO/SUBJECT header block; split it off the body.
subject = "Submission - Journal of Mathematical Sciences, Vol. 8 Issue 1"
body = letter
if letter.lstrip().upper().startswith("TO:"):
    lines = letter.splitlines()
    sep = next(i for i, l in enumerate(lines) if not l.strip())
    header = "\n".join(lines[:sep])
    body = "\n".join(lines[sep:]).lstrip()
    for line in lines[:sep]:
        if line.upper().startswith("SUBJECT:"):
            subject = line.split(":", 1)[1].strip()

msg = EmailMessage()
msg["From"] = "jzbannister@atbu.edu.ng"
msg["To"] = TO
msg["Subject"] = subject
msg.set_content(body)

pdf = ATTACHMENT.read_bytes()
msg.add_attachment(pdf, maintype="application", subtype="pdf", filename="Zachary-sharp-bounds-food-insecurity-Nigeria.pdf")

print(f"from    : {msg['From']}")
print(f"to      : {TO}")
print(f"subject : {subject}")
print(f"body    : {len(body)} characters")
print(f"attach  : {ATTACHMENT.name}, {len(pdf)/1e6:.2f} MB")

if dry:
    print("\n--dry-run: nothing sent")
    sys.exit(0)

if not CREDENTIALS.exists():
    sys.exit(f"\nno credentials file at {CREDENTIALS}\nsee the docstring at the top of this script")

user, password = [l.strip() for l in CREDENTIALS.read_text(encoding="utf-8").splitlines()[:2]]

context = ssl.create_default_context()
with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context, timeout=60) as s:
    s.login(user, password)
    s.send_message(msg)

print("\nsent.")
