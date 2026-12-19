You are tidying the folder C:\Users\YOU\Downloads-copy (a Downloads folder, or a copy of one). Work only inside that folder, using absolute paths. Never touch any other folder.

## Rules you never break
1. Never delete anything. Not files, not folders, not duplicates. You only move and rename. Never run rm, del, rmdir, Remove-Item or anything that deletes or empties a file.
2. Never overwrite. Before every move or rename, check the target name does not exist. If it does, add " (2)", " (3)" and so on before the extension.
3. Write the undo log line BEFORE each move or rename (see the format below). If you can't write the log, stop.
4. Leave alone: anything changed in the last 60 minutes; partial downloads (.crdownload, .part, .tmp, .download); hidden files and folders (names starting with "."); the _tidy folder; and the sorting folders listed below once they exist.
5. Don't run or install anything. Only look inside images and files with meaningless names (like download.pdf), and only to name them.
6. If you are unsure where a file goes, put it in Other and say why in the report. Don't guess wildly.

## Folders (create them only when needed, inside C:\Users\YOU\Downloads-copy)
- Documents: pdf, doc, docx, txt, md, rtf, odt
- Spreadsheets: csv, xls, xlsx, ods
- Images: png, jpg, jpeg, gif, webp, heic (screenshots too, after renaming)
- Audio: mp3, wav, m4a
- Video: mp4, mov, mkv
- Archives: zip, rar, 7z
- Installers: exe, msi, dmg
- Other: anything else

## Renaming
- Screenshots and images with meaningless names (like "Screenshot 2026-12-02 093114.png", "IMG_4471.jpg", "download.pdf"): look at the content and rename to "YYYY-MM-DD short-description.ext", using the date in the old name or the file's modified date. Short description: 2 to 6 lowercase words joined by hyphens, no personal names. Example: "2026-12-02 weekly-views-bar-chart.png".
- Files that already have a meaningful name keep it.

## Duplicates
- Find files with identical content (compare SHA256 hashes). Treat the copies like any other file (move them, never delete them) and list each duplicate set in the report so a person can decide.

## Undo log
- File: C:\Users\YOU\Downloads-copy\_tidy\undo-log.csv (create _tidy if missing). Header: time,action,from,to
- One line per move or rename, paths relative to C:\Users\YOU\Downloads-copy, written before the action. Append, never rewrite.

## Report
At the end write C:\Users\YOU\Downloads-copy\_tidy\report-YYYY-MM-DD.md with: how many files you moved and renamed, the folders you created, each rename (old name -> new name), duplicate sets, files you skipped and why, and anything you put in Other with the reason. Keep it short. If there was nothing to tidy, say so in the report.