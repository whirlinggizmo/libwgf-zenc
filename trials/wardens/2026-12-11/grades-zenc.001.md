# Grades: Wardens, zenc.001

| # | item | grade | seen |
|---|---|---|---|
| 1 | Window 1280x720, resizable, arena framed, HUD at edges | met | main.zc set_size 1280x720 + resizable; app.zc:1966 sw/sh read per frame, HUD/touch use sw/sh; update_camera_fov:1353 widens fov for narrow windows |
| 2 | Title | met | title.png: "Wardens", Best 0:00 (title-crowd.png shows saved Best 0:11), Play/Quit, warden idle in the middle; app.zc:1983 turns her 0.6 rad/s |
| 3 | Fullscreen on Play; Quit ends | met | ui_title app.zc:1508 request_fullscreen, 1510-1512 wgf_app_quit |
| 4 | Pause: Esc/P, Resume/Restart/Title, volume slider, saved | met | pause.png shows all three buttons and a 0-100% slider; keys app.zc:1989; save_game writes best+volume, called on resume/restart/title |
| 5 | Game over screen | met | late.png/play-later.png: Time survived 0:11, Level 1, Enemies defeated 3, "A new best!", Restart, Title; ui_over:1591 |
| 6 | Ground 40x40 with grid, low walls nothing passes | met | ground.glsl grid on 40x40 plane (app.zc:1629); walls at +-20.5 scaled low (1643); warden clamped 19.4, enemies 19.5, bullets removed past arena |
| 7 | Camera 55 deg from 14 m, follows smoothly; sun + fill | met | app.zc:1849 offset 14*sin/cos(55deg), follow smoothing 5; directional sun and fill lights 1833-1842; play shots match |
| 8 | Warden from four Adventurer parts on one skeleton | met | rebuild_warden:338 merges 4 parts + weapon on parts[1]'s skeleton; play.png/move.png show a whole, correctly posed figure |
| 9 | Moving: keys, arrows, stick, 5 m/s, no faster diagonal, faces move | met | read_move:1085 normalises >1, update_warden:1123 speed*dt, yaw to atan2; move.png shows her moved right, running, facing right |
| 10 | Touch stick appears at landing, moves her, stops on lift | met | update_touch:1299 stick origin at the press (not on buttons), feeds read_move via stick_vx/vy, reset on release/up; drawn 1429 |
| 11 | Touch buttons: pause top right, switch bottom right with both, no move | met | rects app.zc:1294-1297, owner=1 so they don't start the stick; shown only after touch_seen and (switch) both weapons; menus use wgf_ui |
| 12 | Animations Idle/Run/attack/HitRecieve/Death | met | resolve_animations:355 finds the clips by armature prefix; warden_anim_update/warden_hurt/hurt_enemy play them; shots show idle and run poses, enemies running |
| 13 | Attack from the waist up while moving | met | warden_attack_anim:410 plays a layer animation rooted at "Abdomen" when moving, full body when standing; move.png shows no attack so code is the judge |
| 14 | Blend 0.2 s between animations | met | play_anim calls use fade 0.2 for idle/run/attack/hit/death (e.g. :415, :443, :456, :469) |
| 15 | Materials as authored, metallic/roughness honoured | met | warden uses glTF materials; enemy.glsl takes base/metallic/roughness copied from source material (poll_variants:503-512); parts look differently finished in shots |
| 16 | Weapon in right hand, follows through animations | met | Sword/Gun merged with the skeleton (rigid on Middle1.R); sword is in her hand in title.png, play.png, move.png |
| 17 | Sword: 0.8 s, 2 m, 120 deg, 10 dmg | met | update_weapons:885 cd 0.8*attack_mult; in_arc reach sword_reach (2.0), half angle PI/3; sword_strike hits every enemy in arc for sword_damage 10 |
| 18 | Gun: 0.5 s, nearest within 12 m in 90 deg, 20 m/s sphere, 6 dmg | met | gun_fire:854 nearest in in_arc(12, PI/4); cd 0.5; bullet 20*dt stepped, first enemy within 0.55 hit for 6; yellow shape3d sphere r 0.14 |
| 19 | Both weapons: last picked held, Q/shoulder switches | met | apply_card CARD_GUN sets held=GUN; switch_weapon on Q, bumpers, touch button (update_warden:1132-1138) |
| 20 | Health 100, bar above head facing camera | met | hp=100; ui_health_tag:1475 draws a screen-space bar at her projected head; red bar above her in play.png/move.png |
| 21 | Enemies: other outfits' parts, red, running | met | make_variants:477 uses outfits 1-9 per slot, tint 255,70,70; play shots/crowd.png show red running figures, intact |
| 22 | Spawn at edge, out of view; 2.5 m/s at her; pushing apart | met | edge_point/request_spawn:615 spawns off-view or via warning; update_enemies:752 2.5*dt toward her; pair push-apart 772-796; crowd.png shows a spread crowd |
| 23 | Contact 8/s; 20 hp +5/min; Hit/Death; sink | met | 8*dt within 0.85 (:807); enemy_max_hp 20+5*floor(t/60); hurt_enemy plays Hit/Death; update_enemies:732 sinks then frees |
| 24 | Waves: 5 start, +10 per 30 s to 200 | met | compute_cap:660 5+10*floor(t/30), capped 200; initial budget = cap |
| 25 | Gems: dropped, small green spinning, pulled within 3 m, 1 xp | met | drop_gem on kill; green octahedron (make_gem_mesh), spin 1078; update_gems pull 3.0+bonus, add_xp(1); no gem in the shots so code is the judge |
| 26 | Death bursts: 40 red sparks, falling, additive, 0.6 s, 2000 | met | SPARK_COUNT 40 burst on kill with red birth colour (:715), life 0.6, gravity -9, ALPHA_MODE_ADD, max 2000, fade to alpha 0; none in the shots |
| 27 | Target ring: thin, sword reach, pulse 1/s, own shader | met | ring.glsl from wgf_world_pos.xz vs centre, radius = sword_reach (:2025), pulse sin(time*2pi); thin ring of about 2 m around her in play.png/move.png |
| 28 | Spawn warnings: red circle filling over 1 s, own shader, fill passed in | met | warn.glsl fills by wgf_instance_value; update_warns:645 sets fill 0..1 over 1 s then spawns; none in the shots |
| 29 | Hit flash white 0.1 s, animated, lit, own shader | met | hurt_enemy:719 flash 0.1 sets instance value 1; enemy.glsl lights then mixes to white; enemy keeps playing Hit anim |
| 30 | XP bar along top; level 2 at 5, +5 each | met | draw_hud:1376 bar and "Lv n" at left; xp_needed = 5*level (5,10,15..); late.png bar at 3/5 |
| 31 | Level up: stop play, three cards, name/icon/text, input | met | begin_level_up suspends the loop; crowd.png shows three cards with name, icon, text, focus ring; wgf_ui tiles give click/tap/arrows/Enter/gamepad |
| 32 | The five cards as the spec gives them | met | apply_card:1014 sharp +5, quick x0.85 on both weapons, reach +0.5, gun once (only offered without gun), bullets only with gun |
| 33 | Gear: random part of an outfit not worn, swapped at once, bonus | met | pick_cards:977 random slot, outfit not worn in any slot; apply_card sets gear, bonuses head +10 hp, body armor, legs +0.5, feet +1; rebuild_warden syncs animation on swap |
| 34 | Cards/buttons from panel.png and button.png as nine-slices | met | style_ui:1438 skins panel (16) and button/tile (14) with borders; title.png/pause.png/crowd.png corners unstretched |
| 35 | HUD: xp bar+level, time, defeated + fps, gear and weapon icons | met | draw_hud:1374 all present in every play shot, all in screen space |
| 36 | Sound: five effects, looping music ducked when paused, volume | met | snd_* played at strike/shot/hit/gem/level; music voice looped, volume 0.5 in pause_game, 1.0 on resume; wgf_audio_set_volume on the slider |
| 37 | --enemies=N and --seed=N; same seed same enemies | met | read_options:1787 get_option_int enemies/seed; cap held at N; spawn_rng seeded from seed; crowd run shows it working |
