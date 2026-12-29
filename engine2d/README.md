# engine2d — Season 3 look (code-drawn 2D comic style, 100% free)

Daniel approved this look on 2026-12-29 (sample + S3E1). Reference: @BeanieSurvives-style detailed 2D survival
documentary. NO image generators (no money for credits; Gemini is restricted). Everything is drawn with cairo.

## Files
- ink.py — Pen: wobbly ink lines (`poly`, `rect`, `line`, `ellipse`), `hatch`, `shade`, `glow`, `text`; paper grain.
- hero.py — the survivor (mustard beanie, grey hoodie, stick limbs). `hero.draw(pen, x, y, scale, pose, t=, expr=, face=)`.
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
5. Check 6 frames of final.mp4, then thumbnail (copy thumb1.py; Daniel's thumbs/<ep> wins if present).
6. Final ≤ ~60 MB, 720p. Upload (RUNBOOK.md upload section).
