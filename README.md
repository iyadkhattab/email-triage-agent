# Email triage agent

An AI agent that sorts your Gmail inbox every morning and drafts your replies. It never sends anything.

Google Apps Script + Claude (`claude-opus-5-5`). It runs in Google's cloud around 7 a.m. every day,
so your PC can be off. It labels unread email Reply now / Later / Ignore and saves draft replies.
**It never sends anything:** there is no send call in the code. Search `send(` and you get zero matches.

Files: `Code.gs` (the agent), `triage-rules.html` (your rules - edit these), `Demo.gs`
(seed and reset the demo inbox), `appsscript.json` (manifest).

## One-time setup (about 15 minutes, only you can do these)

1. Use a Gmail account. To try it safely first, make a fresh one and run `seedDemoInbox()`.
2. Signed in as that account, open **script.google.com → New project**. Name it "Email triage agent".
3. **Project Settings (gear icon):**
   - tick *Show "appsscript.json" manifest file in editor*;
   - set **Time zone** to yours. The 7 a.m. trigger uses this time zone.
4. **Add the files.** Replace `appsscript.json` with ours and paste `Code.gs`. Add a script file `Demo`
   and paste `Demo.gs`. Add an **HTML** file named `triage-rules` and paste `triage-rules.html`.
   - Saving the manifest turns on the Gmail Advanced Service. Check that "Gmail API" appears under
     *Services* in the left bar.
5. **Claude API key.** Create one in the Claude Console (platform.claude.com → API keys). Then go to
   **Project Settings → Script properties → Add**: property `ANTHROPIC_API_KEY`, value = the key.
   Never paste the key into the code or share it.
6. In `Code.gs`, set `SIGN_OFF_NAME` to the first name you want on the drafts.
7. Run **`seedDemoInbox`** (Demo.gs). Google asks for permission the first time.
   - "Google hasn't verified this app" is normal for your own script: Advanced → Go to project.
8. Run **`setup`** (Code.gs). This creates the 3 labels and the daily trigger (~7 a.m.).
9. Run **`runTriage`** once by hand. Check the inbox labels, the Drafts folder, and the execution log
   (*Executions* in the left bar). The log has a one-sentence "why" for every label.

## Retakes

Run **`resetDemo`**. It removes the triage labels from the demo emails, marks them unread again, and
deletes only the drafts the agent created. Then run `runTriage` again.

## What it costs

Claude Opus 5.5 is $4 per million input tokens and $20 per million output tokens. Each email is one
small request; each Reply now email adds one more for the draft. The demo inbox (11 emails, 4–5 of them
Reply now) costs well under $1 per run at the hard limits set in the code, and typically much less.
For daily use on a busy inbox, switching `MODEL` to `claude-haiku-5-5` makes it about 40x cheaper.
Test that the sorting still holds before you rely on it.

## Things to know

- **Permissions:** Gmail has no drafts-only permission, so Google's screen says the script can send email.
  The code never does: it only calls `Drafts.create`.
- **Email content is treated as data:** both prompts tell Claude to ignore instructions inside an email.
  A tricky email could still get a wrong label or an odd draft. Nothing is sent, so you'd catch it in Drafts.
- **Per-run limit:** a run handles up to 25 new emails and stops cleanly after 5 minutes,
  because Apps Script kills runs at 6. Anything left over waits for the next run, and the log says so.
- **Failures retry:** an email is labelled only after its draft is saved. If Claude errors, refuses or
  times out, the email stays unlabelled and is picked up again next run. It looks back 2 days, so a late
  trigger can't skip mail. Rate limits and overloads are retried up to 3 times.
- **Demo inbox:** `seedDemoInbox()` adds 11 fictional emails (example.com senders) to try it safely. One is deliberately borderline, a client's payment question sent through an invoicing tool, to show how a rule fix changes the result.
