# rotarykid-shorts

Storage for The Rotary Kid YouTube Shorts.

- `queue/` holds each finished Short. From here Claude uploads it to the channel as a private video and adds it to the private playlist "Upload queue (automation - do not delete)".
- The Zapier workflow "Rotary Kid daily Shorts" makes the next queued video public at 9 AM, 2 PM and 7 PM IST, after any videos still waiting in the Google Drive "To post" folder.
