| # | item | grade | seen |
|---|---|---|---|
| 1 | Window 1280x720, resizable, arena framed, HUD at edges | met | main.zc: set_size 1280x720, resizable, EXPAND presentation; HUD uses safe_visible edges (app.zc:1339) |
| 2 | Title: Wardens, best, Play/Quit, warden idling and turning | met | title.png: title, 'Best: 0:08', Play/Quit, warden upright with sword in hand; face += 0.6*dt (app.zc:1799) |
| 3 | Play fullscreen; Quit ends game | met | start_play(true) requests fullscreen (app.zc:1226); Quit calls wgf_app_quit (1486) |
| 4 | Pause: Esc/P, Resume/Restart/Title, volume slider saved with best | met | pause.png panel with three buttons and 0-100 slider; keys app.zc:1781; save_now writes best+volume (292) |
| 5 | Game over screen | met | late.png: time survived, level, enemies defeated, 'A new best!', Restart, Title |
| 6 | Ground 40x40 grid, low walls nothing passes | met | grid in all shots, brick wall in title.png; walls scaled low (app.zc:1592), positions clamped to arena (961) |
| 7 | Camera ~55 deg from 14 m, smooth follow; sun and fill | met | offset (0,11.47,8.03)=14 m at 55 deg, smoothing 6 (1810); sun + fill directional lights (1736-1745) |
| 8 | Warden from four Adventurer parts on one skeleton | met | make_warden_mesh merges 4 parts + weapon on body skeleton (321); shots show a whole intact figure |
| 9 | Moving: WASD/arrows/stick, 5 m/s, diagonal normalised, faces move dir | met | move_input/update_warden dt-scaled at speed 5, normalised (913-962); move.png faces right |
| 10 | Touch stick appears where finger lands, stops on lift | met | update_touch sets stick origin on press off buttons, clears on release (1279-1293) |
| 11 | Touch buttons: pause top right, switch bottom right with both | met | update_touch/draw_touch: pause at top right, switch only with both weapons, neither starts the stick (1271-1278) |
| 12 | Animations Idle/Run/attack/HitRecieve/Death | met | update_warden_animation picks each clip (434-464); play/move shots show idle and run/slash poses |
| 13 | Attack from waist up while moving | met | layer clip rooted at 'Abdomen' over Run when moving (460); move.png slash upper body with legs running |
| 14 | Changes blend over 0.2 s | wrong | base changes use 0.2 (428) but moving-attack layer play/stop fade is 0.1 (456, 460) |
| 15 | Materials as authored, metallic/roughness | met | warden keeps glTF materials; enemy shader copies base_color, metallic, roughness (477); shots show varied surfaces |
| 16 | Weapon in right hand following animations | met | Sword/Gun merged as rigid mesh on hand bone (331-337); title.png and move.png sword in hand |
| 17 | Sword every 0.8 s, 2 m, 120 deg, 10 dmg | met | update_weapons: interval 0.8*mult, reach, cos>=0.5, damage 10 (993-1023) |
| 18 | Gun every 0.5 s, nearest 12 m in 90 deg, glowing sphere 20 m/s, 6 dmg | met | update_weapons 1026-1061; bullets 20 m/s, first enemy hit, 6 dmg (1076, 1103), unlit yellow sphere |
| 19 | Both weapons: last picked held, Q/shoulder switches | met | pick_card gun sets held=1 (891); Q and bumpers call switch_weapon (976-981) |
| 20 | Health 100, bar above head facing camera | met | hp 100; red bar above her head in play.png (ui_health_bar 1456) |
| 21 | Enemies: other outfits' parts, tinted red, running | met | outfits 1-9 merged, red tint, Run (518-549); crowd.png red varied outfits running |
| 22 | Spawning at edge out of view, 2.5 m/s, pushing apart | met | pick_spawn on arena edge preferring out of view (575); step 2.5*dt (724); separation pass (741); crowd.png |
| 23 | Contact 8/s; hp 20 +5/min; HitRecieve, Death, sink | met | 8*touching*dt (783); enemy_health_at (271); hit/death clips and sinking (683-715) |
| 24 | Waves: 5 start, +10 per 30 s, up to 200 | met | wave_cap = 5+10*floor(t/30) capped at 200 (275-280) |
| 25 | Gems: dropped, small, green, spinning, pulled within 3 m, 1 xp | met | drop_gem on kill; green spinning stretched sphere; pull=3, gain_xp(1) (1121-1147) |
| 26 | Death bursts: 40 red sparks, falling, additive, fade 0.6 s, 2000 | met | burst_at 40 with red birth colour, gravity, ADD alpha, life 0.6, fade to 0, max 2000 (676, 1673-1683) |
| 27 | Target ring: thin, sword reach wide, pulses 1/s, own shader on ground coords | met | ring.glsl uses wgf_world_pos, sin(time*2pi); radius sword_reach (1317); thin ring in play.png |
| 28 | Spawn warnings: red circle fills over 1 s by own shader, fill passed in | met | warning.glsl fill_r=r*info.w; fill=clamp(1-pend_t) set each frame (605-606); none in the shots |
| 29 | Hit flash white 0.1 s, animated, own shader | met | flash=0.1, instance_value mixes lit colour to white in enemy.glsl; skinned/lit |
| 30 | XP bar on top; level 2 at 5 gems, +5 each | met | draw_hud bar + 'Lv'; xp_needed=5*level, carry-over subtracts 5*(level-1) (815-818); bar in shots |
| 31 | Level up: play stops, three cards name/icon/text, click/arrows+Enter/pad | met | begin_levelup suspends loop, 3 tiles with icon and name/desc, focus card0 (815-877, 1512) |
| 32 | Cards as the spec gives them | met | blade +5, hands x0.85 both intervals, reach +0.5, gun once, bullets extra shot at next nearest (886-893, 1027-1051) |
| 33 | Gear: random part of other outfit, swapped without jump, bonus | met | random slot/outfit differing from worn, named 'Witch Head' etc (858-871); bonuses 896-899; sync_animation on swap (389) |
| 34 | Cards/buttons nine-sliced from panel.png/button.png | met | title.png and pause.png buttons/panel crisp unstretched corners; skins with borders (1419-1438) |
| 35 | HUD: xp bar+level, time, defeated+fps, gear/weapon icons, screen-fixed | met | draw_hud (1338-1383); all shots show them fixed to window |
| 36 | Sound: five effects, music loop ducked at pause, volume | met | play_sound for each effect; music looped, bus 0.5 on pause (1241), master volume from slider (1505) |
| 37 | --enemies=N and --seed=N, same seed same enemies | met | wgf_app_get_option_int enemies/seed (1708-1722); spawn_rng seeded, cap held at N (276) |

met 36, wrong 1, missing 0, can't tell 0
