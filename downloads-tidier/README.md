# Downloads tidier

An AI agent that tidies a Downloads folder every night. It sorts files into folders by type, renames
screenshots by what's in them, lists duplicates for you to check, and writes an undo log. It deletes nothing.

It runs as a scheduled task in the Claude desktop app (Claude Code). There's no code to write, and nothing to buy
beyond your Claude plan.

## Files
- `agent-prompt.md`: the task's instructions. The rules come first.
- `.claude/settings.json`: Accept edits mode, plus deny rules for deleting in both Bash and PowerShell.
- `undo.py`: puts files back using the undo log. It never overwrites and never deletes.

## Set it up
1. **Test on a copy first.** Copy your Downloads folder to something like `C:\Users\YOU\Downloads-copy`.
2. Put `.claude/settings.json` inside that folder, so the path is `...\Downloads-copy\.claude\settings.json`.
3. In `agent-prompt.md`, replace `C:\Users\YOU\Downloads-copy` with your folder's real path.
4. In the Claude desktop app, open **Scheduled** in the sidebar and create a new task. Paste the prompt. Then:
   - set the folder to your copy (under Advanced settings, keep it on this computer);
   - set the permission mode to **Accept edits**;
   - set the schedule to Daily.
5. Click **Run now** once and read `_tidy/report-YYYY-MM-DD.md`.

## Undo
```
python undo.py C:/Users/YOU/Downloads-copy            # put everything back, newest first
python undo.py C:/Users/YOU/Downloads-copy --last 1   # just the last move
python undo.py C:/Users/YOU/Downloads-copy --dry-run  # show what it would do
```

## Honest limits
- It only runs while the app is open and the computer is awake. A missed run happens once, on wake. That's why
  it skips partial downloads and anything changed in the last hour.
- The deny rules blocked `rm` and `Remove-Item` in our test, but Anthropic's docs say deny rules aren't a security
  boundary. The real safety net is that it only moves files, never overwrites, and logs every move.
- It can name a file wrong. Skim the report. If all you need is sorting by file type, a free rule-based tool
  like DropIt does that without AI.

From the YouTube channel Practical AI & Automation (@practicalaiandautomation).
