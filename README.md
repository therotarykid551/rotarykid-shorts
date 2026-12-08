# rotarykid-shorts

Upload queue for The Rotary Kid YouTube Shorts.

- `queue/` holds each finished Short. Claude uploads it to the channel as a private video.
- `queue.json` lists those private videos in posting order.
- The Zapier workflow "Rotary Kid daily Shorts" makes the next one public at 9 AM, 2 PM and 7 PM IST, after any videos still waiting in the Google Drive "To post" folder.
