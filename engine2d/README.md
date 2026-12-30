# engine2d — Season 3 look (code-drawn 2D comic style, 100% free)

Daniel approved this look on 2026-12-29 (sample + S3E1). Reference: @BeanieSurvives-style detailed 2D survival
documentary. NO image generators (no money for credits; Gemini is restricted). Everything is drawn with cairo.

## Files
- ink.py — Pen: wobbly ink lines (`poly`, `rect`, `line`, `ellipse`), `hatch`, `shade`, `glow`, `text`; paper grain.
- hero.py — the survivor (NAVY beanie + pompom, RED scarf, green backpack, grey hoodie, stick limbs — matches Daniel's thumbnails). `hero.draw(pen, x, y, scale, pose, t=, expr=, face=)`.
  Poses: stand scared pull phone crouch sit push fold + `walk_pose(t)`, `run_pose(t)`, `zombie_walk(t)`.
  kind='zombie' (green-grey, white eyes), kind='civ' (other people, `top=` shirt colour). Exprs: calm worry fear tired relief.
  Always pass keyword args (t=, expr=, face=). Feet y on the floor line; scale 1.05–1.15 for medium shots.
- scenes.py / scenes2.py — 1600x900 backgrounds (drawn once) + per-frame extras + cream cards
  (card_rule, card_day, card_title, supplies/food/water/pressure data cards, card_end).
- ep1.py + ep1_script.py — the full S3E1 build (82 shots). COPY THESE for a new episode.
- sample.py — shared helpers (runners/crowd, shutter, camera ease, grade, vignette+grain).
- thumb1.py — thumbnail example (big hero left with warm glow, threat right, red eyes, 2-line Anton text).

## Making a new episode (daily run)
1. `pip install --break-system-packages cairocffi kokoro-onnx soundfile opencv-python-headless`; Kokoro model files
   from GitHub releases (see stick-figure skill / tools) into /home/claude/models; copy fonts/*.ttf to ~/.fonts + fc-cache.
2. Copy engine2d/ to /home/claude/s3, then `epN.py` + `epN_script.py` from ep1. Write the script: 80–95 shots,
   1,150–1,350 words, rows = (background_key, overlay spec, camera, narration). Camera keys: push close pan_r pan_l
   aerial shake static — vary them, never the same twice in a row.
3. New location = new background functions (add to a new `scenesN.py`). Keep rich detail: furniture, props, wall
   texture/hatching, light pools (`glow`), shading (`shade`), a window/view where possible. Reuse old backgrounds
   only when the story is really there. Every episode needs ≥1 aerial/top-down, ≥1 POV (gap/window/peephole/binoculars).
4. `python3 epN.py stills 0 5 10 …` → LOOK at the contact sheet: hero not overlapping furniture, nothing cut off,
   text readable. Fix, then `nohup python3 epN.py &` (≈20–25 min for 8–9 min of video at 1280x720, 24 fps).
5. Check 6 frames of final.mp4. THUMBNAIL = the Daniel file named in the SEASON3.md row (thumbs/s2eXX.jpg) — mandatory;
   only if the row names none, make one with thumb1.py.
6. QUALITY (Daniel 2026-12-29: "the videos are on low quality"): render 1920x1080 (OW/OH in epN.py), backgrounds
   supersampled (scenes.SS = 1.6) so zooms stay sharp, x264 crf 20 while rendering. Final upload file (GitHub raw limit 100 MB): 2-pass x264 `-preset medium -b:v 1350k` (+ aac 128k) — tested
   2026-12-29: same sharpness as crf 20 at ~88 MB for 8:24. Never below 1080p, never single-pass crf > 23. Render in 2 parallel parts
   (`python3 epN.py part 0 <mid> A` and `part <mid> <end> B`, then `python3 epN.py finish`) — ~35 min.
7. Upload (RUNBOOK.md upload section). ALWAYS run Zapier upload_video_thumbnail with the video id after the upload
   (or set the thumbnail in Studio) and confirm it took — Daniel checks that every Divine video has its thumbnail.
