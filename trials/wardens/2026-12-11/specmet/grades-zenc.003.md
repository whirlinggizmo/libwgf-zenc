| # | item | grade | seen |
|---|---|---|---|
| 1 | Window 1280x720, resizable, framed, HUD at edges | met | main.zc:23-27 size, resizable, EXPAND presentation; app.zc:1551 widens fov below 16:9; HUD uses safe-visible (app.zc:1580) |
| 2 | Title | met | title.png: "WARDENS", "BEST: 0:07", Play/Quit, warden idling turned side-on; app.zc:1904 turns her 0.5 rad/s |
| 3 | Fullscreen on Play; Quit ends | met | app.zc:1703 request_fullscreen(true); 1706-1708 wgf_app_quit |
| 4 | Pause | met | pause.png: Resume/Restart/Title, volume slider 80%; Esc/P at app.zc:1817; save_game writes best+volume (264-270), on resume/title |
| 5 | Game over | met | late.png: time survived, level, enemies defeated, "A NEW BEST!", Restart/Title; app.zc:1763 |
| 6 | Ground 40x40 grid, walls | met | shots show grid and low walls; wgf_draw_grid(40,1.0) app.zc:1924; player clamped to ARENA-0.5 (962) |
| 7 | Camera 55 deg / 14 m, follow, sun+fill | met | app.zc:1567-1572 smoothed follow at 55 deg, 14 m; sun and fill lights at 1460-1469 |
| 8 | Warden from four Adventurer parts | met | app.zc:1480-1486 four parts on shared clips; title.png/play.png body intact, sword in hand |
| 9 | Moving | met | tick_input app.zc:919-976: WASD/arrows/stick, 5*dt, normalised, faces movement; move.png she has moved right |
| 10 | Touch stick | met | read_touch app.zc:1629-1672 spawns stick at finger-down off buttons, feeds t_ix/t_iz, clears on release |
| 11 | Touch buttons | met | ui_hud app.zc:1793-1804 pause top right, switch bottom right when has_gun; read_touch skips button presses |
| 12 | Animations | met | boot_finish finds Idle/Run/Sword_Slash/Gun_Shoot/HitRecieve/Death (1534-1539); warden_anim_update 304-323 |
| 13 | Attack from waist up while moving | met | start_attack app.zc:628 plays layer from "Abdomen" when moving; move.png sword arm raised while running |
| 14 | Blends over 0.2 s | wrong | Warden main clips 0.2 (321) but enemy hit/death blend 0.1 (521, 530), attack layer 0.1 in / 0.15 out (292, 300) |
| 15 | Materials as authored | met | warden uses glTF materials (colours differ in shots); enemy shader copies base_color/metallic/roughness (383-386) |
| 16 | Weapon in right hand | met | Sword/Gun parts on the shared skeleton (1487-1488); title.png and move.png sword at her hand, synced on show (329) |
| 17 | Sword | wrong | interval 0.8, 10 dmg, 120-degree arc (dot<0.5) right, but hits out to reach+0.3 = 2.3 m (app.zc:646), not 2 m |
| 18 | Gun | met | gun_fire 679-716: 0.5 s, nearest within 12 m, 90-degree arc (0.7071), glowing unlit sphere 20 m/s, 6 dmg, stops on hit |
| 19 | Both weapons | met | card_pick sets holding=1 on Gun (891); Q/bumper -> switch_weapon (1826-1831, 1808) |
| 20 | Health 100, bar above head | met | play.png red bar above her head; ui_hud 1786-1791 projects head to screen, hp/max_hp |
| 21 | Enemies | met | red-tinted enemies running in play/move/crowd shots; other outfits' parts merged (1232-1242), tint at 449 |
| 22 | Spawning, 2.5 m/s, pushing apart | met | spawn_request 548-604 edge candidates out of view first; 2.5*dt toward her (1025); grid push-apart (1028-1051); crowd.png |
| 23 | Contact, health, hit/death, sinking | met | 8*touching*armor*dt (1069); hp 20+5/min (458); HitRecieve/Death (521, 530); sinks and released (1002-1006) |
| 24 | Waves | met | max_alive 617-622: 5+10 per 30 s, cap 200; --enemies overrides (618) |
| 25 | Gems | met | gem_drop 489-511 small low-poly green emissive crystal, spins; pulled within pull (3 m), +1 xp (1149) |
| 26 | Death bursts | met | burst of 40 red sparks (524), life 0.6, gravity, ADD alpha, max 2000 (1346-1356) |
| 27 | Target ring | met | play.png/move.png thin pulsing ring; ring.glsl from wgf_world_pos.xz, radius = reach (1918), pulse fmod(time,1) (1919) |
| 28 | Spawn warnings | met | warning.glsl disc filled from middle by `fill` uniform; tick_spawn sets fill = 1 - t over 1 s (1092); no warning visible in shots |
| 29 | Hit flash | met | enemy.glsl lit PBR mixes to white by instance value; set 1.0 on hit, cleared after 0.1 s (527-529, 1009-1012); hit clip keeps playing |
| 30 | Experience bar, levels | met | play.png/late.png bar and "LV"; need = 5*level (1212) so 5, 10, 15... |
| 31 | Level up | met | crowd.png: three cards with icon, name, text; loop suspended (881); wgf_ui_tile modal (1748) |
| 32 | The cards | met | card_pick 886-900: +5 sword, x0.85 interval, +0.5 reach, Gun once (offered only if !has_gun), More bullets |
| 33 | Gear | met | make_cards 865-874 random slot and outfit other than worn; gear_start/gear_poll swap hidden then synced (344-374); bonuses 896-899; crowd.png "Casual Body +10% armor" |
| 34 | Nine-slice skins | met | title.png/pause.png/crowd.png buttons and panel corners unstretched; skins set at app.zc:1384-1396 |
| 35 | HUD | met | play.png: xp bar with Lv, time, enemies defeated, FPS, gear and weapon icons, all screen-space (draw_hud 1579-1627) |
| 36 | Sound | met | five effects played at slash/shot/hit/gem/level; music loops, bus ducked to 0.5 on pause (798); master bus = volume (1900) |
| 37 | Run options | met | enemies/seed read via wgf_app_get_option_int (1436-1437), seed reseeds rng at start_run (752); crowd.png shows --enemies=200 |
