| # | item | grade | seen |
|---|---|---|---|
| 1 | Window 1280x720, resizable, framed, HUD at edges | met | main.zc:25-29 EXPAND presentation 1280x720, resizable; app.zc:341-346 widens fov on narrow aspect; HUD uses safe_visible (ui.zc:81) |
| 2 | Title: name, best, Play/Quit, warden idling and turning | met | title.png: WARDENS, Best 0:00, Play/Quit, warden whole, sword in hand, idle pose; app.zc:299 turns at 0.55 rad/s (title-crowd.png shows saved Best 0:10) |
| 3 | Play goes fullscreen; Quit ends | met | app.zc:154 request_fullscreen on Play; app.zc:553 wgf_app_quit; ui.zc:245-246 |
| 4 | Pause: Esc/P, Resume/Restart/Title, volume slider saved with best | met | app.zc:519-522, ui.zc:252-272; pause.png shows panel, three buttons, Volume 80% slider; app.zc:14-20 saves best and volume |
| 5 | Game over screen | met | late.png: Time survived 0:10, Level 1, Enemies defeated 3, New best time!, Restart/Title; ui.zc:295-318 |
| 6 | Ground 40x40 grid, low walls nothing passes | met | ground.glsl grid, shots show grid and wall at edge; app.zc:228-230 clamps warden to arena less radius; enemies clamped too |
| 7 | Camera ~55deg from 14 m, follows smoothly; sun and fill | met | app.zc:347-362 pitch 55, dist 14, damped follow; world.zc:86-95 directional sun and top fill |
| 8 | Warden from four Adventurer parts on one skeleton | met | world.zc:250-256 four parts sharing Animations.glb; play.png/move.png/title.png show a complete, correctly posed warden |
| 9 | Moving: WASD/arrows/stick, 5 m/s, no faster diagonal, faces move, walls | met | app.zc:198-235 fixed-step dt, normalised vector, facing from move; move.png shows her shifted right and running |
| 10 | Touch stick | met | ui.zc:149-194 stick starts at finger down off buttons on play, zeroes on release |
| 11 | Touch buttons | met | ui.zc:132-163, 196-206 pause top right and switch bottom right once gun held; presses on them skip the stick; menus are UI widgets |
| 12 | Animations Idle/Run/attack/Hit/Death | met | world.zc:300-352 selects each clip; title.png idle, move.png run with slash, death at app.zc:524-526 |
| 13 | Attack from waist up while moving | met | world.zc:292-293 layer animation rooted at Abdomen while moving; move.png shows slash upper body over running legs |
| 14 | Blend over 0.2 s | met | world.zc:293, 304 fades of 0.2 on base and layer |
| 15 | Materials as authored, metallic/roughness honoured | met | warden uses glTF materials as loaded (shots show varied surfaces); enemy_material_for copies base, metallic, roughness into GGX shader (world.zc:384-398) |
| 16 | Weapon in right hand, follows through animations | met | title.png and move.png: sword held in her right hand, moving with her pose; Sword.glb/Gun.glb share skeleton and clips (world.zc:257-262) |
| 17 | Sword 0.8 s, 2 m, 120 deg, 10 damage | met | app.zc:241-244, world.zc:821-838: reach w_reach, cos(60deg) half-arc, damage 10 |
| 18 | Gun 0.5 s, 12 m, 90 deg, glowing sphere 20 m/s, 6 | met | world.zc:841-878 nearest within 12 m, cos(45deg); 786-814 20 m/s first hit 6; unlit glowing sphere with halo |
| 19 | Both weapons: last picked held, Q/shoulder switches | met | app.zc:91 gun card sets held=gun; app.zc:191-195, 517-520 Q/bumper switch |
| 20 | Health 100, bar above head facing camera | met | app.zc:108; ui.zc:216-225 screen-space bar at her head; red bar above her in play.png/move.png |
| 21 | Enemies: other outfits' parts, red, running | met | world.zc:16-19, 431-436 merged parts of outfits 1-9 tinted red, Run; crowd.png shows red varied outfits running |
| 22 | Spawning at edge, out of view; 2.5 m/s; push apart | met | world.zc:568-611 edge point out of view else warning; 636-637 2.5 m/s; 650-677 grid separation; crowd.png shows spread crowd |
| 23 | Contact 8/s, health 20 +5/min, Hit/Death, sink | met | world.zc:711-715 8 per touching per s; data.zc:321-323; damage_enemy hit anim, kill death then sink (698-710) |
| 24 | Waves 5, +10 per 30 s, to 200 | met | data.zc:314-319 cap 5+10*floor(t/30) up to 200; app.zc:250-257 |
| 25 | Gems: green, spinning, pulled within 3 m, 1 xp | met | world.zc:482-499 on kill, 733-757 pull at 3 m (+bonus) gives xp; app.zc:328 spinning; green gem seen in crowd.png |
| 26 | Death bursts: 40 red additive sparks, fading 0.6 s, 2000 | met | world.zc:183-193, 501-504: 40 per kill, life 0.6, gravity, additive, max 2000; red/white glow in crowd.png |
| 27 | Target ring from own shader, pulsing | met | ring.glsl from world xz distance, radius w_reach, pulse sin(2*pi*t); thin cyan ring in play.png/move.png |
| 28 | Spawn warnings: red circle filling over 1 s, own shader | met | warn.glsl fills from middle by instance value; world.zc:596-607, warns_tick 1 s, app.zc:335-337 passes fill (none visible in shots) |
| 29 | Hit flash white 0.1 s, own shader on animated lit enemy | met | damage_enemy sets flash 0.1 (world.zc:518); app.zc:319 instance value; enemy.glsl lit GGX mixes to white while skinned |
| 30 | XP bar along top; level 2 at 5, +5 each | met | hud ui.zc:84-96 bar and LV; data.zc:310-312 5*level; play.png 0/5 |
| 31 | Level up: stops play, three cards, pick by click/tap/arrows/Enter/pad | met | app.zc:164-169 suspends and offers three; ui.zc:274-293 modal tiles with icon and text (no card shot; relies on UI navigation) |
| 32 | Cards as spec | met | app.zc:40-100: +5 damage, -15% time, +0.5 reach, gun once, +1 bullet (gun only) |
| 33 | Gear: random part, swapped at once, bonus | met | app.zc:55-63, 93-98 random slot/outfit differing from the worn part, bonuses; world.zc:363-371 swap with animation sync |
| 34 | Cards and buttons nine-sliced from panel/button | met | title.png and pause.png panels and buttons with intact corners; ui.zc:40-67 |
| 35 | HUD complete, none turns with camera | met | play.png: XP bar and LV, time top left, Defeated and FPS top right, four gear icons and weapon icon at bottom; all 2D |
| 36 | Sound: five effects, music loop ducked, volume | met | world.zc:41-46; plays at app.zc:168, 751, 836, 875, 268; music loop and 0.5 duck while paused (app.zc:534); wgf_audio_set_volume |
| 37 | Run options --enemies, --seed | met | app.zc:466-468, 122; cap from enemies (data.zc:315); crowd.png shows 200 at once; spawns from seeded rng |

met: 37, wrong: 0, missing: 0, can't tell: 0
