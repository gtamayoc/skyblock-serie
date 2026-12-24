# First-time player setup
tag @s add sb_joined
teleport @s 0.5 65.5 0.5 0 0
spawnpoint @s 0 65 0
scoreboard players set @s sb_coins 100
scoreboard players set @s sb_level 1
scoreboard players set @s sb_rank 0
scoreboard players set @s sb_quests_done 0
scoreboard players set @s sb_home_cd 0
scoreboard players set @s sb_hud_off 0
scoreboard players set @s sb_daily_prog 0
scoreboard players set @s sb_daily_done 0
scoreboard players set @s sb_q1 0
scoreboard players set @s sb_q2 0
scoreboard players set @s sb_q3 0
scoreboard players set @s sb_q4 0
scoreboard players set @s sb_q5 0
scoreboard players set @s sb_q6 0
scoreboard players set @s sb_q7 0
scoreboard players set @s sb_q8 0
scoreboard players set @s sb_q9 0
scoreboard players set @s sb_q10 0
scoreboard players set @s sb_q11 0
scoreboard players set @s sb_q12 0
function skyblock:quests/daily_snapshot
team join sb_r0 @s
function skyblock:ui/give_guide_book
title @s times 10 70 20
title @s title {"text":"Skyblock Serie","color":"gold","bold":true}
title @s subtitle {"text":"Edicion Especial · giutaca123","color":"aqua"}
playsound minecraft:entity.player.levelup master @s ~ ~ ~ 0.8 1.2
tellraw @s [{"text":"\n========================================\n","color":"dark_gray"},{"text":"  BIENVENIDO A ","color":"yellow","bold":true},{"text":"SKYBLOCK SERIE\n","color":"gold","bold":true},{"text":"  Supervivencia clasica + dinamicas de servidor\n","color":"gray"},{"text":"  Usa tu ","color":"white"},{"text":"[Libro Guia]","color":"aqua","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_menu"},"hover_event":{"action":"show_text","value":{"text":"Click para abrir el Menu Principal","color":"yellow"}}},{"text":" o escribe /trigger sb_menu\n","color":"white"},{"text":"  Regalo inicial: ","color":"gray"},{"text":"+100 SkyCoins\n","color":"gold"},{"text":"========================================","color":"dark_gray"}]
