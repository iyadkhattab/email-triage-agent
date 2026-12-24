# The morning job list

Reads the public job lists of the companies you pick, keeps only what is new, and has Claude pick the ones worth a look.
For each pick it copies one line from the post that fits you and one that doesn't. It never applies for you.

| File | What it does |
|---|---|
| `companies.txt` | your companies, one per line, plus the title words to keep on the first day |
| `cv.md` | an example CV of an invented person. Replace it with yours, and keep the "no" lines |
| `jobs.py` | reads the lists and writes what is new. Python 3, nothing to install |
| `prompt.md` | what Claude does with the new jobs. It writes `today.md` |
| `check_quotes.py` | run `python check_quotes.py .` afterwards: checks that the lines Claude quoted are really in the posts (skips quotes under 12 characters) |

## Set it up

1. Put the files in one folder. Edit `companies.txt` and `cv.md`.
2. Run `python jobs.py` yourself once, to see that every company answers.
3. Open the folder in the Claude desktop app and send the text of `prompt.md`. Allow it to run `python jobs.py`.
4. Read `today.md`. If a pick is wrong, add a line to the CV's "does not want" list.
5. Happy with it? Put the same prompt in a scheduled task. The computer has to be awake with the app open.

## Finding a company's name

Open one of its jobs and look at the address: `boards.greenhouse.io/COMPANY`, `jobs.lever.co/COMPANY` or `jobs.ashbyhq.com/COMPANY`.
Not every company uses these three, and some hide it behind their own address.

## Limits

- It only sees the companies on your list, and a job can stay up after it's been filled.
- Claude can still judge wrong. The quoted lines are there so you can check.
- Reading many posts uses part of your Claude limits. Start with ten companies.
- Run it once a day, not every minute: these are other people's servers. Check each site's terms.
