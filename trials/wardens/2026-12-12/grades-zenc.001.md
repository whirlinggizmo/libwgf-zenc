| # | item | grade | seen |
|---|---|---|---|
| 1 | Window 1280x720, resizable, framed, HUD at edges | met | main.zc:12-16 sets 1280x720, resizable, EXPAND presentation; app.zc:1295-1302 widens fov for narrow windows; HUD uses presentation_get_visible (app.zc:1341) |
| 2 | Title | met | title.png: "WARDENS", "Best: 0:00" (title-crowd.png shows Best 0:12), Play and Quit, warden idle in the middle, intact with sword in hand; app.zc:1918 turns her 0.6 rad/s |
| 3 | Play fullscreen; Quit ends | met | app.zc:1454-1464 requests fullscreen on Play; Quit calls wgf_app_quit |
| 4 | Pause | met | pause.png: Resume, Restart, Title and a volume slider; app.zc:1906 Escape/P, slider 0-100 (1481), save_game writes best+volume (281) |
| 5 | Game over | met | late.png: Time survived 0:12, Level 1, Enemies defeated 2, "A new best time!", Restart and Title; app.zc:1537-1560 |
| 6 | Ground, grid, low walls | met | Grid on the ground in the play shots; wall model scaled to 0.3 high (app.zc:1660); walker and enemies clamped to WALK=19.4 inside the walls |
| 7 | Camera 55 deg / 14 m, follows, sun and fill | met | app.zc:1309-1314 (ang 55 deg, 14 m, exponential follow); sun and fill lights at 1631-1640; play shots show the top-down view |
| 8 | Warden from four Adventurer parts on one skeleton | met | app.zc:414-428 four parts with shared clips; title.png and play shots show a whole, correctly posed body |
| 9 | Moving, 5 m/s, no faster diagonally, faces move direction | met | app.zc:1171-1207 normalises the vector, speed*dt, yaw turns toward the move; move.png shows her moved right and leaning that way (camera lag matches 5 m/s) |
| 10 | Touch stick | met | app.zc:1122-1161: stick appears at the landing point, not on a button, feeds mx/mz, ends on release |
| 11 | Touch buttons | met | app.zc:1110-1118 and 1135-1137 pause at top right, switch at bottom right only with both weapons, the stick is not started on them; drawn only once touched (1401) |
| 12 | Animations | met | app.zc:373-403 Idle, Run, Sword_Slash/Gun_Shoot, HitRecieve, Death looked up by name (1838-1848); poses in the shots look right |
| 13 | Attack from the waist up while moving | met | app.zc:384-387 and 360-369 play the attack as a layer masked at "Abdomen" over Run on all six models |
| 14 | Blend over 0.2 s | wrong | The warden blends at 0.2 (app.zc:395), but enemies blend hit and death at 0.1 (app.zc:660, 676) and start Run at 0.0 (525) |
| 15 | Materials as authored | met | Warden uses parts' own materials (title.png shows varied shading); enemy flash material copies base_color, metallic and roughness (app.zc:315-320) |
| 16 | Weapon in right hand, follows | met | Sword.glb/Gun.glb models share the clips (app.zc:421-426); sword sits in her hand in title.png, play.png, move.png |
| 17 | Sword | met | app.zc:794-808 reach d<=sword_reach, half arc 60 deg about wyaw, damage sword_dmg=10; cooldown 0.8*cd_mult (1223) |
| 18 | Gun | met | app.zc:830-867 nearest within 12 m and 45 deg half arc, 0.5 s cooldown (1228); bullet 20 m/s unlit glowing sphere, first hit, 6 damage (869-898) |
| 19 | Both weapons | met | app.zc:975 gun card sets held=1 (last picked); Q or bumper toggles (1211-1216) |
| 20 | Health 100, bar above head facing camera | met | hp=100; draw_health_bar (app.zc:1420) screen-space bar above her head, visible in play.png and move.png |
| 21 | Enemies | met | crowd.png and pause.png: red-tinted figures in mixed outfits (witch hats etc.), running, intact; app.zc:456-458 outfits 1-9 tinted |
| 22 | Spawning, 2.5 m/s, pushing apart | met | app.zc:546-582 spawns on the edge, out of view if possible; 709 moves 2.5 m/s at her; grid push-apart 713-737; crowd.png shows them spread around her without stacking |
| 23 | Contact, health, HitRecieve, Death, sinking | met | app.zc:1256 8*touching*dt; hp 20+5*floor(t/60) (505); HitRecieve/Death (660, 676); sink then freed (759-767) |
| 24 | Waves | met | app.zc:598-603 5 + 10*floor(t/30), capped at 200 |
| 25 | Gems | met | app.zc:607-648 gem dropped on kill, small green emissive spinning mesh (1724-1735), flies in within pull=3 m, +1 xp |
| 26 | Death bursts | met | app.zc:661-662 burst of 40 red sparks; emitter life 0.6, gravity, ADD blend, max 2000 (1751-1766) |
| 27 | Target ring | met | ring.glsl from world xz, radius=sword_reach, 1 Hz sine pulse, thin; play.png shows a ring about 2 m radius |
| 28 | Spawn warnings | met | warn.glsl circle filled by wgf_instance_value; app.zc:570-596 fill passed as t over 1 s, enemy spawns at 1.0 |
| 29 | Hit flash | met | flash.glsl lit PBR on the model's own material, mix to white by instance value; flash 0.1 s (app.zc:673-674); animation continues |
| 30 | Experience bar; level 2 at 5 gems, +5 each | met | late.png bar at 2/5 with "Lv 1"; xp_needed=5*level (app.zc:987) |
| 31 | Level up | met | enter_levelup suspends the loop and shows three tiles with icon and text (app.zc:1491-1511); wgf_ui gives click, tap, arrow keys, Enter, pad focus on tiles (wgf_ui.h:40-52); no level-up shot to check |
| 32 | The cards | met | app.zc:909-985 Blade +5, Hands x0.85, Reach +0.5, Gun once (Bullets after), as spec |
| 33 | Gear | met | app.zc:926-933 random slot and an outfit not worn; swap_part syncs animation with another part (432-440); bonuses at 980-983; text "<Outfit> <Slot>" (966) |
| 34 | Nine-slice skins | met | title.png and pause.png: button and panel corners unstretched; app.zc:1336, 1576-1607 |
| 35 | HUD | met | play.png: bar with "Lv 1", time top left, Defeated and FPS top right, four gear icons and weapon icon at bottom; all drawn in 2D |
| 36 | Sound | met | app.zc:1793-1805 five effects and looping music, played at slash, shot, hit, gem, level; music bus 0.5 when paused (1087); master volume follows slider |
| 37 | Run options | wrong | --enemies and --seed read via wgf_app_get_option_* (app.zc:1774, 1786), but the one rng also feeds gem spin (613), enemy outfits at rig creation (456) and phase (526), so enemy positions depend on kill timing and the same seed doesn't give the same enemies |
