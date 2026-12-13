| # | item | grade | seen |
|---|---|---|---|
| 1 | Window 1280x720 resizable, framed, HUD at edges | met | main.zc:30-32 sets size/resizable; app.zc:1783-1790 widens fov when narrower; HUD laid out from win_w/win_h |
| 2 | Title | met | title.png: "WARDENS", "BEST: 0:00", Play, Quit, warden standing upright, turning (app.zc:1969, 0.6 rad/s), sword at her right hand |
| 3 | Play fullscreen; Quit ends | met | app.zc:1679 request_fullscreen on Play; 1682 wgf_app_quit |
| 4 | Pause: Resume/Restart/Title/volume, saved | met | pause.png shows all four; Esc/P app.zc:1205; save_game writes "best volume" on resume/restart/title (252-258) |
| 5 | Game over | met | app.zc:1747-1773 time, level, enemies defeated, "A new best!", Restart, Title; best set in finish_run (1327) |
| 6 | Ground 40x40 grid, low walls | met | shots show grid floor and low walls; ARENA 20 (app.zc:15), warden and enemies clamped to WALL_IN (1814, 805) |
| 7 | Camera 55 deg from 14 m, follows; sun + fill | met | app.zc:1796-1803 pitch 55, dist 14, exp smoothing; sun and fill directional lights 1882-1891 |
| 8 | Warden from four Adventurer parts on one skeleton | met | app.zc:416-424 four parts at outfit 0 under w_root with shared clips; play/move/title shots show intact figure |
| 9 | Moving 5 m/s, no faster diagonal, faces move | met | app.zc:1169-1191 normalised input, 1813-1818 speed*dt and yaw; move.png shows her moved right and turned |
| 10 | Touch stick | met | app.zc:1119-1167 stick at press point off buttons, stops on release; fed into move_input (1187) |
| 11 | Touch buttons | met | pause_rect top right, switch_rect bottom right only if has_gun; tapped presses skip stick (1134-1135); drawn when touch_seen (1635) |
| 12 | Animations Idle/Run/attack/Hit/Death | met | clips resolved 304-309; idle/run 370, slash/shoot 987,1054, hit 823, death 834; shots show her posed normally |
| 13 | Attack from waist up while moving | met | app.zc:342-347 layer animation rooted at "Abdomen" over running base when w_moving; whole body when standing (349) |
| 14 | Blends over 0.2 s | wrong | Base changes use 0.2 (373), but the waist-up attack fades in 0.1 (345) and out 0.15 (334); enemy changes use 0.08/0.1/0.15 (594-598, 749) |
| 15 | Materials as authored | met | Warden uses glTF materials; enemy shader copies base_color, metallic, roughness (449-452); shots show varied surfaces |
| 16 | Weapon in right hand | met | Sword.glb/Gun.glb share the clips and sync to the body (381-383, 345); sword in her hand in title.png, play.png and move.png |
| 17 | Sword 0.8 s, 2 m, 120 deg, 10 | wrong | Cooldown, arc (cos>=0.5) and damage are right, but it hits out to reach+0.35 = 2.35 m (app.zc:996), beyond the 2 m ring |
| 18 | Gun | met | 0.5 s*mult (1828); nearest within 12 m, cos>=0.7071 (1039-1041); 20 m/s sphere, first enemy along the step, 6 damage (1016, 1071-1087) |
| 19 | Both weapons | met | Gun card sets held=1 (963); Q or bumper toggles (1194-1202, 1952-1955) |
| 20 | Health 100, bar above head facing camera | met | w_hp 100; bar projected over her head (1626-1631); red bar above her in play shots, partly emptied in play-later.png |
| 21 | Enemies: other outfits, red, running | met | make_enemy uses outfits 1-9 (481); tint 255,70,60 (507); shots show red running figures, normally posed |
| 22 | Spawning, 2.5 m/s, pushing apart | met | pick_edge on the arena edge, off-screen where possible (603-633); speed 2.5 (738); pairwise push (771-792); crowd.png shows the swarm |
| 23 | Contact 8/s; health 20+5/min; Hit/Death/sink | wrong | Health, HitRecieve, Death and sinking are right (529-531, 594-598, 765), but touching is one boolean (808-811): 8 damage/s in total however many enemies touch her |
| 24 | Waves | met | current_cap 5+10*floor(t/30) up to 200 (635-640); --enemies overrides |
| 25 | Gems | met | spawn_gem on kill (596); small spinning green cube (1457-1462, 876); flies at 3 m+bonus (850-858); add_xp(1). Not visible in shots |
| 26 | Death bursts | met | burst 40 (581); 2000 max, life 0.6, gravity -14, ADD blend, red to transparent (1445-1453) |
| 27 | Target ring | met | ring.glsl from world_pos.xz, sin(time*2pi) pulse; radius = sword_reach (1838); thin ring in play shots |
| 28 | Spawn warnings | met | warn.glsl fills from the middle by instance value; 1 s fill (715); not seen in shots |
| 29 | Hit flash | met | enemy.glsl mixes to white by instance value on lit textured enemy; flash 0.1 s (588, 743-747) |
| 30 | XP bar, levels | met | Bar along the top with level number at left; need=5*level, carry-over (841-843, 973-975); bar filling in play-later.png |
| 31 | Level up | met | open_levelup suspends loop (882); crowd.png/late.png show three cards with name, icon, text; UI focus handles arrows/Enter/click/pad |
| 32 | The cards | met | Sharper +5, Quick x0.85 for both weapons, Long reach +0.5, Gun only if no gun, More bullets only with gun (893-983, 1031, 1055) |
| 33 | Gear | met | Random part of an outfit not worn (915-928); swap_part then finish_swaps syncs animation before showing (386-414); bonuses at 965-972 |
| 34 | Nine-slice skins | met | title.png/pause.png/cards: panel and button art with undistorted corners (app.zc:1497-1530) |
| 35 | HUD | met | play shots: XP bar with level at left, time top left, Defeated and fps top right, four gear icons and weapon icon bottom; screen-space |
| 36 | Sound | met | slash 988, shot 1053, hit 822, gem 868, level 883; music loops on music bus, 0.7 to 0.35 when paused (1317); slider sets master bus |
| 37 | Run options | met | --enemies (1870) and --seed (1867, rng seeded) read via wgf_app_get_option_int |
met 34, wrong 3, missing 0, can't tell 0
