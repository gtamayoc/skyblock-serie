execute if score @s sb_q7 matches 2 run tellraw @s {"text":"[Misiones] Ya reclamaste: Viajero del Nether.","color":"gray"}
execute if score @s sb_q7 matches 2 run return 0
execute unless score @s sb_q7 matches 1 run tellraw @s {"text":"[Misiones] Aun no completas: Viajero del Nether (Entra al Nether Skyblock).","color":"red"}
execute unless score @s sb_q7 matches 1 run return 0
scoreboard players set @s sb_q7 2
scoreboard players add @s sb_coins 250
scoreboard players add @s sb_quests_done 1
scoreboard players add @s sb_level 1
tellraw @s {"text":"[MISION COMPLETADA] Viajero del Nether! +250 SkyCoins y +1 Nivel de Isla.","color":"green","bold":true}
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.9 1
function skyblock:quests/rank_update
