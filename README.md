# Email Thread Organizer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![Offline](https://img.shields.io/badge/Offline-Yes-brightgreen)

Group `.eml` files in a folder into conversation threads by normalised subject — fully offline, using only the standard library.

## Features

- Parses real `.eml` files with Python's `email` package
- Strips `Re:` / `Fwd:` / `Fw:` prefixes to group replies together
- Shows message count, date span, and participants per thread
- Demo mode creates six sample emails and organises them

## How to Run

```bash
python3 email_thread_organizer.py --folder ./my-mail
python3 email_thread_organizer.py --demo
```

## Example Output

```
6 messages in 3 thread(s):

1. Project update  (3 messages, 2026-12-01 -> 2026-12-01)
   People: Asha <asha@example.com>, Shabd <shabdvyas9@gmail.com>
   - 2026-12-01 09:00  Asha <asha@example.com>  [01.eml]
   - 2026-12-01 10:15  Shabd <shabdvyas9@gmail.com>  [02.eml]
   - 2026-12-01 11:30  Asha <asha@example.com>  [03.eml]

2. Weekend cricket match  (2 messages, 2026-12-02 -> 2026-12-02)
   People: Ravi <ravi@example.com>, Shabd <shabdvyas9@gmail.com>
```

## Author

**Shabd Vyas** — Junior AI Engineer
