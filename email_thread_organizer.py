#!/usr/bin/env python3
"""Email Thread Organizer - group .eml files in a folder into conversation threads.

Reads every .eml file in a folder, parses sender/subject/date with the stdlib
email package, normalises the subject (strips Re:/Fwd:) and groups messages
into threads, then prints a summary per thread.

Usage:
    python3 email_thread_organizer.py --folder ./my-mail
    python3 email_thread_organizer.py --demo   (creates sample .eml files in /tmp)
"""
import argparse
import os
import re
import sys
import tempfile
from email import policy
from email.parser import BytesParser
from email.utils import parsedate_to_datetime

SUBJECT_PREFIX = re.compile(r"^(re|fwd|fw)\s*:\s*", re.IGNORECASE)


def normalize_subject(subject):
    subject = (subject or "(no subject)").strip()
    while SUBJECT_PREFIX.match(subject):
        subject = SUBJECT_PREFIX.sub("", subject).strip()
    return subject


def load_messages(folder):
    messages = []
    for name in sorted(os.listdir(folder)):
        if not name.lower().endswith(".eml"):
            continue
        path = os.path.join(folder, name)
        with open(path, "rb") as f:
            msg = BytesParser(policy=policy.default).parse(f)
        date = None
        try:
            date = parsedate_to_datetime(msg["Date"]) if msg["Date"] else None
        except (TypeError, ValueError):
            date = None
        messages.append({
            "file": name,
            "from": str(msg["From"] or "unknown"),
            "subject": normalize_subject(msg["Subject"]),
            "raw_subject": str(msg["Subject"] or "(no subject)"),
            "date": date,
        })
    return messages


def organize(messages):
    threads = {}
    for m in messages:
        threads.setdefault(m["subject"], []).append(m)
    for thread in threads.values():
        thread.sort(key=lambda m: (m["date"] is None, m["date"]))
    return threads


def make_demo_folder():
    folder = tempfile.mkdtemp(prefix="demo-mail-")
    samples = [
        ("01.eml", "Asha <asha@example.com>", "Project update", "Mon, 01 Dec 2026 09:00:00 +0530"),
        ("02.eml", "Shabd <shabdvyas9@gmail.com>", "Re: Project update", "Mon, 01 Dec 2026 10:15:00 +0530"),
        ("03.eml", "Asha <asha@example.com>", "Re: Project update", "Mon, 01 Dec 2026 11:30:00 +0530"),
        ("04.eml", "Ravi <ravi@example.com>", "Weekend cricket match", "Tue, 02 Dec 2026 18:00:00 +0530"),
        ("05.eml", "Shabd <shabdvyas9@gmail.com>", "Fwd: Weekend cricket match", "Tue, 02 Dec 2026 19:05:00 +0530"),
        ("06.eml", "Meera <meera@example.com>", "Invoice #1042", "Wed, 03 Dec 2026 08:45:00 +0530"),
    ]
    for fname, sender, subject, date in samples:
        with open(os.path.join(folder, fname), "w", encoding="utf-8") as f:
            f.write(f"From: {sender}\nSubject: {subject}\nDate: {date}\n\nDemo body.\n")
    return folder


def main():
    parser = argparse.ArgumentParser(description="Group .eml files into conversation threads.")
    parser.add_argument("--folder", help="Folder containing .eml files")
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()

    if args.demo:
        folder = make_demo_folder()
        print(f"Demo folder: {folder}")
    elif args.folder:
        folder = args.folder
        if not os.path.isdir(folder):
            print(f"Folder not found: {folder}")
            sys.exit(1)
    else:
        parser.error("give --folder, or use --demo")

    messages = load_messages(folder)
    if not messages:
        print("No .eml files found in that folder.")
        return
    threads = organize(messages)
    print(f"\n{len(messages)} messages in {len(threads)} thread(s):\n")
    for i, (subject, msgs) in enumerate(sorted(threads.items(), key=lambda kv: -len(kv[1])), 1):
        people = sorted({m["from"] for m in msgs})
        dates = [m["date"] for m in msgs if m["date"]]
        span = f"{dates[0].date()} -> {dates[-1].date()}" if len(dates) > 1 else (str(dates[0].date()) if dates else "no date")
        print(f"{i}. {subject}  ({len(msgs)} message{'s' if len(msgs) != 1 else ''}, {span})")
        print(f"   People: {', '.join(people)}")
        for m in msgs:
            print(f"   - {m['date'].strftime('%Y-%m-%d %H:%M') if m['date'] else '????'}  {m['from']}  [{m['file']}]")
        print()


if __name__ == "__main__":
    main()
