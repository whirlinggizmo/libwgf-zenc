| # | item | grade | seen |
|---|---|---|---|
| 1 | Window 1280x720, resizable, framed, HUD at edges | met | main.zc sets 1280x720 + resizable; app.zc:1114-1124 widens fov for narrow windows; HUD uses safe_visible rect (draw_hud) |
| 2 | Title | met | title.png: "Wardens", "Best: 0:00", Play/Quit, warden large, idle, turned partly away (spin 0.6 rad/s, app.zc:1694), sword in hand, body well posed |
| 3 | Play fullscreen; Quit ends | met | app.zc:1264 wgf_window_request_fullscreen(true) on Play; 1267 wgf_app_quit |
| 4 | Pause | met | pause.png: Resume/Restart/Title + volume slider 80%; Esc/P at app.zc:1702, P resumes 1291; save.txt holds best time + volume (529-533), saved on leaving pause |
| 5 | Game over | met | late.png/crowd.png: Time survived, Level, Enemies defeated, "A new best!", Restart/Title; menu_over app.zc:1322 |
| 6 | Ground 40x40, grid, walls | met | ground.glsl grid on 40x40 plane; title.png shows wall; player and enemies clamped to the arena (app.zc:805, 952) |
| 7 | Camera 55 deg / 14 m, smooth, sun + fill | met | app.zc:1131-1137 pitch 55, dist 14, exp smoothing; sun + fill directionals 1603-1612; play shots match |
| 8 | Warden from four Adventurer parts, one skeleton | met | rig_init app.zc:136 loads 4 parts + shared clips; play.png/move.png/title.png zoomed: intact, correctly posed |
| 9 | Moving | met | read_move/sim_player app.zc:724-807: WASD/arrows/stick, 5 m/s*dt, normalised diagonal, yaw=atan2; move.png runs and faces the move direction |
| 10 | Touch stick | met | update_touch app.zc:749-794: stick spawns at press point off the buttons, feeds read_move, cleared on release |
| 11 | Touch buttons | met | app.zc:754-769, 1228-1238: pause top right, switch bottom right once has_gun; presses on them don't start the stick |
| 12 | Animations | met | resolve_anims 1638-1643, update_warden_pose 880-898: Idle/Run/Slash/Shoot/HitRecieve/Death; standing attack replaces base; zoomed shots show clean poses |
| 13 | Attack from the waist up while moving | met | rig_apply app.zc:200 play_layer_animation from "Abdomen" while moving; move.png shows sword raised with legs running |
| 14 | Blend over 0.2 s | wrong | base changes blend 0.2 (app.zc:190) but the attack layer starts with 0.1 (app.zc:200) |
| 15 | Materials as authored | met | warden uses glTF materials unchanged; enemy_material copies base_color/metallic/roughness (app.zc:326-341); shots show varied surfaces |
| 16 | Weapon in right hand | met | Sword.glb/Gun.glb parts on the shared skeleton (app.zc:148-149); sword in hand in title, play, move shots |
| 17 | Sword | met | app.zc:818-837: 0.8 s*interval, d<=reach(2), dot>=0.5 (120 deg), 10 damage |
| 18 | Gun | met | app.zc:838-873, 506-519, 1021-1047: 0.5 s, 12 m, dot>=0.7071 (90 deg), nearest, 20 m/s sphere, first hit, 6 damage |
| 19 | Both weapons | met | apply_card Gun sets held=1 (app.zc:617); Q/bumper/touch toggles (874-877) |
| 20 | Health 100, bar above head | met | play.png: green bar above head, drawn via world_to_screen each frame (app.zc:1209) |
| 21 | Enemies | met | play/move/pause/crowd shots: red-tinted other-outfit characters (outfits 1-9), running, bodies well formed (zoomed move.png) |
| 22 | Spawning, 2.5 m/s, push apart | met | edge_point + in_view retry (app.zc:415-462), 2.5*dt toward her (920), pairwise push (925-941); crowd.png shows a dense swarm |
| 23 | Contact, health, hit, death, sink | met | 8*touching*armor*dt (967); hp 20+5*floor(t/60) (384); HitRecieve/Death poses, sink then release (905-913) |
| 24 | Waves | met | app.zc:1009 min(200, 5+10*floor(t/30)); enemies=N holds cap |
| 25 | Gems | met | drop_gem on kill (712); small green spinning crystal (1519-1528, 1072-1074); fly within pull 3 m (1057); +1 xp |
| 26 | Death bursts | met | emitter app.zc:1508-1515: burst of 40 at kill (713), red, gravity, ADD alpha mode, life 0.6, max 2000 |
| 27 | Target ring | met | ring.glsl mode 0 from world_pos, pulse sin(time*2pi), radius=reach (update_ring 1140); thin blue ring in play shots |
| 28 | Spawn warnings | met | ring.glsl mode 1 disc fill from middle; fill set 0..1 over 1 s from game (app.zc:985); queued when in view (449-457) |
| 29 | Hit flash | met | enemy.glsl lit skinned shader mixes to white by instance value; flash_t 0.1 drives it (app.zc:959-964) |
| 30 | XP bar, levels | met | bar + "Lv 1" top (draw_hud 1169-1177), green fill in late.png; need=5*level (5,10,15...) check_level 1079 |
| 31 | Level up | met | check_level suspends loop, menu_levelup shows 3 wgf_ui_tile cards with icon + name/text, focus/click/gamepad via ui; no shot shows one |
| 32 | The cards | met | make_cards/apply_card app.zc:572-627: +5 dmg, interval*0.85, reach+0.5, Gun only if none, More bullets (bullets++) |
| 33 | Gear | wrong | swap, bonuses, icon, name right (app.zc:601-626, rig_swap), but the outfit only differs from the one in that slot, not from all she wears (603) |
| 34 | Nine-slice skins | met | title.png/pause.png/late.png: button and panel art with unstretched corners; skins with 14/16 px borders (app.zc:1357-1383) |
| 35 | HUD | met | play shots: xp bar + level, time top left, Defeated + fps top right, four gear icons + weapon icon bottom; all screen space |
| 36 | Sound | met | five effects played (app.zc:835, 869, 972, 1068, 1087); music loops, bus ducked to 0.5 on pause (631, 1555); master volume from slider |
| 37 | Run options | met | wgf_app_get_option_int("enemies"/"seed") app.zc:1581-1583, seeded rng for spawns/outfits; crowd.png shows the swarm at 200 |

met: 35, wrong: 2, missing: 0, can't tell: 0
