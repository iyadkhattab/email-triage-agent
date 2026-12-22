# Monday price watch (Claude Code scheduled task)

Every week, a small script saves a copy of each pricing page on your list. Claude reads the saved copies, compares
them with last time, and writes a one-page report: what changed, what didn't, and what it couldn't check.
Every change comes with a receipt: the old line and the new line, quoted, with the two files they came from.

Files:
- `fetch.ps1`: saves every page in `pages.txt` into `snapshots\<date_time>\` (an .html copy, a .txt copy and `fetch-log.csv`). Claude may run it but not edit it.
- `prompt.md`: the whole agent. Paste it into the scheduled task.
- `pages.txt`: one page per line, a short name then the address. It lists the made-up demo pages from the video; swap in yours.
- `.claude/settings.json`: Accept edits, allows only `.\fetch.ps1`, denies editing `fetch.ps1` and `pages.txt` and web tools.
- `example-report.md`: a real report from a scheduled run on the demo pages (2026-12-22).

## What you need
- A paid Claude plan and the Claude desktop app, on Windows (that's what I tested).
- The computer on and the app open when the task is due. A missed run catches up once when the computer wakes or the app opens (from the docs; I haven't tested it).

## Setup
1. Make a folder and put these files in it, keeping `settings.json` inside `.claude`.
2. Edit `pages.txt` with your pages.
3. Claude desktop app: Scheduled > New task. Under Advanced settings turn on "Only on this computer", pick the folder, paste `prompt.md`. Set the permission mode to Accept edits.
4. Click Create, then Run now. Check the report, and open each page's `.txt` copy: if you can't see the prices there, the agent can't either (pages that load prices with JavaScript won't work).
5. Edit the task: Weekly, pick a day and time.

If you run `fetch.ps1` yourself in PowerShell and Windows says it isn't digitally signed, it's because the file came
from the internet. Read it first, then right-click > Properties > Unblock, or run `Unblock-File .\fetch.ps1`.

## What I tested, and what I didn't
On small made-up pages, runs minutes apart: every comparison right, 13 started by hand and one by the schedule.
Price changes, a changed feature, added, removed and renamed plans, a reworded page (correctly ignored), a page that
returned 404, a redirect and an empty page. Not tested: sites that block automated visits, pages built with
JavaScript, a missed run after sleep, and whether the deny rule really stops edits to `fetch.ps1`.
A page that returns a block message with status 200 would count as loaded; check the `.txt` copies.

## Site terms
Before you add a real page, read the site's terms. If they say no to bots, scraping or automated access, leave it
out. Public pages only, once a week, no logins, and if a site blocks you, take that as the answer. This isn't legal advice.
