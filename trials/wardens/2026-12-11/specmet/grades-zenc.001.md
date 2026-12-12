| # | item | grade | seen |
|---|---|---|---|
| 1 | Window 1280x720, resizable, framed | met | main.zc:16-19 size, resizable, EXPAND presentation; app.zc:1222-1229 fov widens for narrow windows, HUD uses visible rect |
| 2 | Title | met | title.png: "WARDENS", "BEST: 0:12", Play/Quit, warden standing in idle pose, sword at hand; app.zc:1711 turns slowly |
| 3 | Fullscreen / Quit | met | app.zc:1078 requests fullscreen on Play; 1342-1345 Quit calls wgf_app_quit |
| 4 | Pause | met | pause.png: Resume/Restart/Title + 0-100 slider; app.zc:1669 Esc/P, 1356 slider, save_game writes best+volume (286) |
| 5 | Game over | met | late.png: Time survived 0:10, Level 1, Enemies defeated 2, Restart/Title; new best label app.zc:1425 |
| 6 | Ground, grid, walls | met | grid in play shots; wall models around edge app.zc:507-513, player/enemy clamped to ARENA (1191, 804); wall visible in title.png |
| 7 | Camera, sun, fill | met | app.zc:1240-1242 55 deg at 14 m, smoothed follow (1237); sun + fill lights 1542-1551 |
| 8 | Warden from four Adventurer parts | met | app.zc:1603 four parts on shared clips; play/move/title shots show a correctly posed whole body |
| 9 | Moving | met | app.zc:1104-1124, 1183-1188: WASD/arrows/stick, 5 m/s times dt, diagonal normalised, faces motion, wall clamp (dt capped at 0.05, 1685); move.png running |
| 10 | Touch stick | met | app.zc:1156-1178 stick appears at press point off the buttons, drives mv, zero on release |
| 11 | Touch buttons | met | app.zc:1130-1155, 1286-1295 pause top right, switch bottom right only with both weapons, presses on them skip the stick |
| 12 | Animations | met | app.zc:343-406 Idle/Run/attack/HitRecieve/Death; screenshots show idle, run, enemy run poses without distortion |
| 13 | Attack waist up while moving | met | app.zc:325-331, 368-370 layer from "Abdomen" when moving, whole body when standing |
| 14 | 0.2 s blends | met | app.zc:320, 330, 375, 399 warden changes use 0.2 s fades |
| 15 | Materials as authored | met | warden parts use their own glTF materials; title.png shows varied skin/cloth/metal surfaces |
| 16 | Weapon in right hand | met | title.png and move.png show the sword at her hand; app.zc:1604-1613 weapon models on same clips, synced (437) |
| 17 | Sword | met | app.zc:827-839 0.8 s, reach 2, cos 0.5 (120 deg), dmg 10 to all in arc |
| 18 | Gun | met | app.zc:868-927 0.5 s, 12 m, cos 0.707 (90 deg), 20 m/s sphere, first enemy along the step, 6 dmg |
| 19 | Both weapons | met | app.zc:1013 gun card makes held=1; Q / bumpers switch (1673, 442) |
| 20 | Health bar | met | app.zc:1313-1322 bar at her head projected to screen; visible green bar over her in play/move shots |
| 21 | Enemies | met | app.zc:1472-1486 parts from outfits 1-9, tinted red (564), Run; red figures in move/crowd shots look intact |
| 22 | Spawning | met | app.zc:654-708 edge candidates, prefers out-of-view, 2.5 m/s straight at her (768), pushed apart (775-795); crowd.png spread out |
| 23 | Contact and enemy health | met | app.zc:1208-1210 8/s per toucher; 548-550 20+5/min; hit/death anims 629-641; sink and remove 740-746 |
| 24 | Waves | met | app.zc:664-669 5 + 10 per 30 s capped at 200 |
| 25 | Gems | met | app.zc:593-616, 933-960 small green spinning sphere, pulled within 3 m (+feet), +1 exp |
| 26 | Death bursts | met | app.zc:626-628, 1585-1595 40 sparks, red, gravity, additive, life 0.6 fading, max 2000 (no burst in shots) |
| 27 | Target ring | met | ground.glsl:13-18 ring from world xz, pulses sin(time*2pi); ring of reach radius in play shots |
| 28 | Spawn warnings | met | ground.glsl:19-24 fill disc grows with area.w; app.zc:716 passes fill over 1 s |
| 29 | Hit flash | met | app.zc:637-638, 749-751 instance value 1 for 0.1 s; enemy.glsl:28-29 mixes lit skinned result to white |
| 30 | Experience bar and levels | met | app.zc:1251-1256 bar + Lv at left (late.png fill 2/5); 931 needs 5*level |
| 31 | Level up | met | crowd.png: three cards with name, icon, text, play stopped (set_state suspends loop); tiles in modal focus/click |
| 32 | The cards | met | app.zc:985-1022 sharper blade, quick hands x0.85, long reach, gun once, more bullets |
| 33 | Gear | met | app.zc:962-983, 1015-1021 random part of an unworn outfit, async swap synced to donor animation, head/body/legs/feet bonuses |
| 34 | Nine-slice skin | met | title.png and pause.png buttons/panel with unstretched corners; skins app.zc:1452-1466 |
| 35 | HUD | met | play shots: xp bar and Lv, time top left, Defeated and fps top right, four gear icons and weapon icon bottom, all screen space |
| 36 | Sound | met | app.zc:835, 891, 1212, 950, 1403 effects; music looped (1532), ducked to 0.5 on pause (1068), master volume from slider |
| 37 | Run options | wrong | options read (1496, 1507) but the one rng also feeds gem spin (601), animation offsets (571), card shuffle (1003), so spawn positions drift with play and a same seed does not give the same enemies |

met 36, wrong 1, missing 0, can't tell 0
