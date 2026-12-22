# Email triage agent (Claude Code, no code, no API key)

> **Also here:** [`downloads-tidier/`](downloads-tidier/), an agent that tidies a Downloads folder every night,
> renames screenshots by what's in them, deletes nothing and keeps an undo log (video 2).
> And [`price-watch/`](price-watch/), a weekly check of pricing pages that quotes the old and new line for every change (video 3).

Every morning around 7, Claude Code reads your unread Gmail, sorts each email into **Reply now**,
**Later** or **Ignore** with your own rules, and saves draft replies for the Reply now pile.
It is told never to send, reply, forward or delete anything. You still press send.

Files:
- `agent-prompt.md`: the whole agent. Paste it into a Claude Code scheduled task.
- `triage-rules.md`: the rules in plain words (they are also inside the prompt; edit both together).
- `seed/`: an optional Apps Script that fills a demo inbox with 11 fictional emails and resets it.

## What you need
- A paid Claude plan (Pro or higher) and the Claude desktop app (Code tab). Runs use your plan's usage; no API key, no extra bill.
- The Gmail connector connected to the inbox you want sorted.
- The computer on and the app open at 7 a.m. If it was closed, the run happens the next time you open the app.

## Setup
1. Connect Gmail: in Claude, Settings → Connectors → Gmail → Connect, and pick the account.
2. In `agent-prompt.md`, replace YOUR_ADDRESS@gmail.com with your Gmail address (two places), edit the rules
   and the "How I write" line, and change the sign-off name.
3. In the Claude desktop app: Code → Scheduled → New task. Paste the prompt, set it to daily at 7:00.
4. Press **Run now** once and check: the three labels, the Drafts folder, and the run's table of
   label + why for every email.

## Safety notes
- Gmail's connector *can* send email; nothing in Google's permissions limits it to drafts. The safety
  comes from the prompt (read, label and draft only) and from the account check at the top, which
  stops the run if it's pointed at the wrong inbox. Every reply waits in Drafts for you.
- Email content is treated as data: the prompt tells the agent to ignore instructions inside emails.
- Try it on a fresh demo inbox first (`seed/`), and read a few runs before pointing it at your real inbox.

## Demo inbox (optional)
In the demo Gmail account, open script.google.com → New project. Replace `appsscript.json` with
`seed/appsscript.json` (turn on "Show appsscript.json" in Project Settings first) and `Code.gs` with
`seed/Demo.gs`. Run `seedDemoInbox` and allow access. `resetDemo` clears the labels, marks the demo
emails unread and deletes the drafts in those threads, for a retake. Neither function sends anything.
