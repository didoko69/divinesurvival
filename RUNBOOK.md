# Automated episode run (scheduled task reads this)

Owner: Daniel. He does NOT review before posting — quality gate is you. If anything fails, do not upload; email him what failed.

1. Setup: repo cloned at /home/claude/divinesurvival. `cd` there, run `bash tools/setup.sh` and install the fonts: `mkdir -p /usr/share/fonts/truetype/google-fonts/ofl/anton && cp fonts/Anton-Regular.ttf /usr/share/fonts/truetype/google-fonts/ofl/anton/`.
2. Decide the episode: FIRST check UPCOMING.md — if it has a "planned" row, that row decides the episode id, title and thumbnail beat (the episode must contain that beat). Otherwise: read SERIES.md (plan + status table), EPISODES.md (posted log), PERFORMANCE.md (latest learnings — apply them).
   Next episode = first "planned" row. Episode id like s1e2. RULE: planned rows that have Daniel's own thumbs/<ep>.jpg/.png ALWAYS come first — never insert new planned rows above them, and if one is out of order, take the first planned row WITH a thumbnail.
3. Write the script following STORY.md (story studio — mandatory) and SERIES.md format rules, then do the STORY.md self-review and save episodes/<ep>/story_check.md (every score 8+, rewrite until it is). Then write `episodes/<ep>/shots.py` following ENGINE.md. Also `thumb.json` ({"line1","line2","glow"}) and
   `thumb_shots.json` (shot 0 = inset scene, shot 1 = main scene with the characters big; see episodes/s1e1). New locations → `ep.js`.
4. Copy engine into work dir and run the mandatory frame check (ENGINE.md). Fix problems.
5. `bash tools/make.sh <ep>` (~30–40 min). Then extract 6 frames from out/<ep>/video.mp4 with ffmpeg and look at them, and check duration 6.5–11 min.
5b. THUMBNAIL: if thumbs/<ep>.jpg or thumbs/<ep>.png exists, it is Daniel's own thumbnail — use it as out/<ep>/thumbnail.jpg (resize to 1280x720 JPEG < 2 MB, no edits). Otherwise follow THUMBNAILS.md — write episodes/<ep>/pro_thumb.json and run `python3 tools/pro_thumb.py <ep>` after make.sh (it overwrites out/<ep>/thumbnail.jpg). Check it full size and at 320x180. Save notes in episodes/<ep>/thumbnail.md.
6. Write `episodes/<ep>/package.json`: {"title","description","tags":[...],"pinned_comment"}. Title pattern "Zombie Outbreak: 30 Days Trapped In/On/At <concrete searchable place>" (NO "| SxEy" — episodes are standalone, see SERIES.md) (search phrase first, never a pure-mystery title — see PERFORMANCE.md 2026-11-29). Keep the exact words "30 Days Trapped" — never swap the verb ("30 Days Buried Under An Avalanche" got 1 view in 3 days while every "30 Days Trapped In/At" winter title got 99–148; suggested videos are 2× our search traffic and cluster on that phrase). Description: 2-line hook, chapters, "New episodes every day", 3 hashtags. Tags 12–18 (zombie outbreak survival, zombie apocalypse survival, zombie survival story, zombie outbreak 30 days, 30 days trapped, animated survival story, stick figure animation, divine survival …).
7. Commit episodes/<ep>/ and push to main.
8. Host files (GitHub releases are blocked for these sessions — use the orphan `media` branch, replaced every run so the repo stays small):
   ```
   rm -rf /home/claude/media && mkdir /home/claude/media && cd /home/claude/media && git init -q -b media
   cp /home/claude/divinesurvival/out/<ep>/video.mp4 /home/claude/divinesurvival/out/<ep>/thumbnail.jpg .
   git add -A && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "media <ep>"
   git remote add origin https://github.com/didoko69/divinesurvival && git push -q -f origin media
   curl -sI https://raw.githubusercontent.com/didoko69/divinesurvival/media/video.mp4 | head -1   # must be 200 (wait ~10 s if 404)
   ```
   URLs: https://raw.githubusercontent.com/didoko69/divinesurvival/media/video.mp4 and …/media/thumbnail.jpg  (video must stay < 95 MB)
9. Upload with Zapier (YouTube app, action upload_video, tool_name youtube_upload_video): title, description, video=<video URL>, thumbnail=<thumb URL>,
   tags, privacy_status "public", category_id "1" (Film & Animation), made_for_kids "false", default_language "en", notify_subscribers "true".
   If the thumbnail did not apply, use action upload_video_thumbnail with the returned video id.
9b. SHORT (EVERY run from 2026-11-30 — Shorts bring the most new viewers + subs on this channel): cut a 45–58 s vertical Short from the scariest beat (it must make sense with no context; end on the cliffhanger line, then a 2 s end card "FULL STORY: 30 DAYS TRAPPED IN <PLACE>" on screen — see PERFORMANCE.md 2026-12-06).
   `ffmpeg -ss <start> -t <dur> -i out/<ep>/video.mp4 -filter_complex "[0:v]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,boxblur=20:2,eq=brightness=-0.2[bg];[0:v]scale=720:-2[fg];[bg][fg]overlay=0:(H-h)/2,drawtext=fontfile=/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf:text='<3-5 WORD HOOK>':fontcolor=#ffd21f:fontsize=80:borderw=6:bordercolor=black:x=(w-tw)/2:y=170" -c:v libx264 -preset veryfast -crf 26 -c:a aac -b:a 128k out/<ep>/short.mp4`
   Put short.mp4 on the media branch (force-push again), check HTTP 200, upload_video with the Divine connection: title "<scary one-line hook>… #shorts" (≤ 60 chars). Pattern (2026-12-06 data): "<one concrete frozen/hidden image>… And <it just moved/woke/came through>" — e.g. "A Face In The Ice… And Its Finger Just Moved #shorts" (1,006 views in 16 h), "The Snow Wall Cracked… And A Hand Came Through #shorts" (344). NO character names or story jargon ("Heat Wakes Them… Ruth Rips Out The Plug" = 32 views). (2026-12-13 data: the payoff is wearing out — "…Eyes Just Opened" used 3× in 4 days and per-Short views fell from 1,006/344 to 45–284; the bell Short held only 12%.) Never reuse a payoff verb used in the last 7 Shorts (check EPISODES.md): rotate e.g. "…And It Started Breathing", "…And It Turned Its Head", "…And It Was Still Warm", "…And It Said My Name". The moving thing must be visible in the FIRST 2 s of the Short, not after a setup. The Short's first frame = that image; the hook text on screen is the same image in 3–5 words, description "Full story: https://www.youtube.com/watch?v=<main id>" + #zombie #survival #shorts, public, category 1, made_for_kids false. Log the Short id in EPISODES.md.
10. Mark the UPCOMING.md row "posted". Update SERIES.md status (POSTED date) and EPISODES.md (ep, date, title, video id/URL). Commit + push.
11. Email Daniel via Zapier Gmail (send email) to didoko289@gmail.com: subject "✅ New episode live: <title>", body = link + pinned comment text to paste.
    Also send a push notification if available.
On failure at any step: no upload; email subject "⚠️ Episode <ep> failed" with the reason; leave work committed on a branch if useful.

## Thumbnail stock check (every run, before the email)
Daniel makes his own thumbnails in an external app and sends them in batches of 7 per channel (14 total). After posting, count the "planned" UPCOMING.md rows that still have their own thumbs/<ep>.jpg/.png.
If 2 or fewer are left (or 0 planned rows remain): add the NEXT 7 rows to UPCOMING.md (dates, <ep>, exact title, 2–4 word thumbnail text — follow STORY.md/PERFORMANCE.md), commit + push, and put at the TOP of the email:
"⚠️ Only N of your thumbnails left — please send the next 7" followed by one ready-to-paste image prompt per new row (16:9, 1280x720, the thumbnail text, scene description, no real people's faces, no logos; style = the same as the thumbnails already in thumbs/).
Also SendUserMessage the same alert. Keep doing it every run until his new images are in thumbs/.
