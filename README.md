# rotarykid-shorts

Storage for The Rotary Kid YouTube Shorts.

- `queue/` holds each finished Short. From here Claude uploads it to the channel as a private video and adds it to the private playlist "Upload queue (automation - do not delete)".
- The Zapier workflow "Rotary Kid daily Shorts" makes the next queued video public at 9 AM, 2 PM and 7 PM IST, after any videos still waiting in the Google Drive "To post" folder.


## Automatic posting (GitHub + Zapier)

1. Put a finished Short in `queue/` named `NN Title.mp4` (lowest number posts first). Optionally add `NN Title.json` with `title`, `description`, `tags`.
2. GitHub Actions (`.github/workflows/post-shorts.yml`) runs at 9 AM, 2 PM and 7 PM IST, sends the oldest queued video to the Zapier workflow "Rotary Kid - GitHub to YouTube Shorts", which uploads it publicly to YouTube, then moves it to `posted/`.
3. Needs one repository secret: `ZAPIER_HOOK_URL` (the Zapier catch-hook URL).
4. Run it by hand from the Actions tab ("Run workflow"), with "Test only" ticked for a dry run.
