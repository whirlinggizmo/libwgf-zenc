| # | item | grade | seen |
|---|---|---|---|
| 1 | Window 1280x720, resizable, framed, HUD at edges | met | src/main.zc:24-28 size, resizable, EXPAND presentation; camera_update widens fov on narrow; hud_draw/title_ui use presentation_get_visible |
| 2 | Title | met | title.png: WARDENS, Best 0:07, Play/Quit; warden idle, yaw += dt*0.5 (app.zc:2075), sword in hand |
| 3 | Play fullscreen; Quit ends | met | app.zc:1848 request_fullscreen then start_game; 1851 wgf_app_quit |
| 4 | Pause | met | pause.png: Resume/Restart/Title + 0-100 slider; Esc/P app.zc:2089; save.txt holds best and volume (write_save 1298) |
| 5 | Game over | met | late.png: Time survived, Level, Enemies defeated, New best, Restart/Title; over_ui 1926 |
| 6 | Ground 40x40, grid, walls | met | play shots: grid, low wall models; ARENA=20 clamps player (1012) and enemies (683) |
| 7 | Camera 55deg/14m, sun+fill | met | offset 0,11.47,8.03 (=55deg, 14m) with follow smoothing 6 (1553); sun + fill directionals 1535-1546 |
| 8 | Warden from four Adventurer parts | met | title.png/play shots: intact, normally posed body; make_part x4 on w_root with Animations.glb |
| 9 | Moving | met | warden_update 983-1011: WASD/arrows/stick, 5 m/s*dt, normalized diagonal, yaw faces move; move.png faces right; clamp to walls |
| 10 | Touch stick | met | touch_update 1802-1830 appears at finger off the buttons; feeds in_x/in_z 992; cleared on release |
| 11 | Touch buttons | met | touch_buttons 1781: Pause top right, Switch bottom right if has_gun; touches over them excluded from stick; menus are UI widgets |
| 12 | Animations | met | warden_anim_update 414: Idle/Run/attack/HitRecieve/Death; enemies Run/Hit/Death (493); shots show running/slashing poses |
| 13 | Attack from waist up while moving | met | warden_layer 352 plays layer from 'Abdomen' while base Run continues; move.png shows slash upper body with running legs |
| 14 | 0.2 s blends | met | warden_play fade 0.2 (433); enemy_anim 0.2 (497) |
| 15 | Materials as authored | met | warden uses authored glTF materials; enemy_material copies base_color, metallic, roughness into shader (457-470) |
| 16 | Weapon in right hand | met | title.png/move.png: sword in hand; weapon models share skeleton and play the same clip (341-350) |
| 17 | Sword | met | sword_strike 846: 0.8s*scale (1022), reach 2, dot>=0.5 = 120deg, 10 dmg |
| 18 | Gun | met | gun_fire 884: 0.5s, nearest within 12, dot>=0.7071 = 90deg; bullets 20 m/s glowing sphere, first hit, 6 dmg (926-956) |
| 19 | Both weapons | met | apply_card 1161 gun sets cur_weapon=1; Q/bumpers switch_weapon 1036-1044 |
| 20 | Health 100, bar above head | met | play shots: green bar above her, world_ui 1771 from world_to_screen at 2.25m; hp 100 |
| 21 | Enemies | met | crowd.png/play.png: red-tinted figures running; merged parts of outfits 1-9 (1475), tint 255,80,72 |
| 22 | Spawning | met | pick_spawn 732 edge points out of view preferred; 2.5 m/s straight at her (647); push-apart 653-680; crowd.png |
| 23 | Contact, health, hit/death, sink | met | warden_contacts 8*touching*dt; hp 20+5/min (551); HitRecieve/Death (609, 596); sinks after death (717-725) |
| 24 | Waves | met | cur_cap 307: 5+10*floor(t/30) capped 200; enemies=N holds cap |
| 25 | Gems | met | gem_drop 564 green spinning gem on kill; flies within 3m (1059-1066); gain_xp(1) |
| 26 | Death bursts | met | burst_sparks 590: 40 red, life 0.6, gravity, ADD alpha mode, max 2000 (1435-1443) |
| 27 | Target ring | met | target_ring.glsl from world_pos.xz, radius=sword_reach (2030), sin(t*2pi) pulse; thin ring visible in play shots |
| 28 | Spawn warnings | met | spawn_warning.glsl fills from middle by geo.w; spawns_update 814 passes pend_t over 1s |
| 29 | Hit flash | met | enemy_damage sets instance value 1 for 0.1s; enemy.glsl mixes to white on lit skinned enemy |
| 30 | Experience bar, levels | met | hud_draw 1709 bar + Lv number; xp_need=5*level (level 2 at 5, then +5) |
| 31 | Level up cards | met | begin_levelup suspends loop; levelup_ui 1884 three modal tiles with icon+name+text, focus/Enter/click/gamepad |
| 32 | The cards | met | offer_cards/apply_card 1123-1175: +5 dmg, 0.85^n interval, +0.5 reach, Gun once, More bullets (gun_fire want=1+n) |
| 33 | Gear | met | make_gear_card 1114 random slot, outfit != worn; equip_swap with sync_animation 389-412; bonuses 1166-1173 |
| 34 | Nine-slice skins | met | title.png/pause.png/late.png: wood panel and buttons with unstretched corners; borders set 14/16 (ui_setup) |
| 35 | HUD | met | play shots: xp bar+Lv, Time, Defeated, FPS, four gear icons + weapon icon, screen-space draws |
| 36 | Sound | met | five sfx called (slash, shot, hit, gem, level); music looped, bus 0.5 on pause (1320); wgf_audio_set_volume from slider |
| 37 | Run options | met | app_init 2036-2039 reads seed and enemies via wgf_app_get_option_int; seeded rng; crowd.png shows enemies=200 worked |

met 37, wrong 0, missing 0, can't tell 0
