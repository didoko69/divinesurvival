# 3D toon engine (since 2026-12-23 — Daniel's chosen look)

Daniel asked for the clean 3D cartoon look of "2,000,000 Zombies vs The Luckiest Man Alive" (@OneLuckyBloke):
a real 3D world with bold dark outlines, bright flat colours, many camera angles (wide, low, over-shoulder, close-up, aerial)
and big word-by-word captions at the bottom. Every new episode is built with this engine. The old 2D SVG engine is retired.

Build: `pip install --break-system-packages bpy` (Blender 5 as a python module, ~400 MB, once per container), `bash tools/setup.sh`, then
`tools/make3d.sh <ep>` → out/<ep>/video.mp4 (1280x720, 24 fps), captions.srt.
Time: ~40–55 s per unique background on 2 CPUs. Keep unique renders ≤ 55 per episode (reuse the same set+cam+actors for consecutive lines and vary `move`).

## shots.py schema (copy the helpers block from episodes/s2e24/shots.py)
`V(text, set, cam, actors, au, voice=, gap=, mood=, move=, snow=, day=, flash=)`
- set: a function in engine3d/kit.py SETS (gas_ext, gas_int, street). ADD NEW SETS for new places (a register('name') function + CAMS presets). Build sets from boxes/cylinders/cones with the tm() toon materials; bright, readable colours; snow scenes use snow_ground()/pine()/mountains().
- cam: a preset name from kit.CAMS[set], or a dict close-up `{'near': actor_index, 'dist': 3, 'side': .4, 'h': .15, 'lens': 32}` (in front of that actor's face), or `{'near': i, 'ots': 1}` over the shoulder, or an explicit `((x,y,z),(tx,ty,tz),lens)`.
- actors: `(kind, x, y, rot, pose, expr)` — kind: you woman kid man walt zombie; rot: degrees or a point `(tx, ty)` to face; poses: stand walk run point hold scared crouch zombie shh wave; expr: calm fear det sad angry scream.
- mood: day | snow | dusk | night (lighting/sky). snow=True adds falling snow. move: in out left right up down fast shake none.
- CARD(a, b) = black title card (time jumps, "TO BE CONTINUED").
- au: same sound keys as the 2D engine (engine/sound.py).

## Look rules
- Every 2–4 lines change the camera angle. Mix: wide establishing → low angle → close-up on a face → over-the-shoulder → aerial.
- Faces must be visible in close-ups (check stills). Characters must not be cut off at the head.
- Check `python3 comp3d.py --still 5 40 120 ...` in work/<ep>/ before the full render; look at the stills.
