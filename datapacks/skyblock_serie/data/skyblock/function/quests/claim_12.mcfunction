execute if score @s sb_q12 matches 2 run tellraw @s {"text":"[Misiones] Ya reclamaste: Magnate del Cielo.","color":"gray"}
execute if score @s sb_q12 matches 2 run return 0
execute unless score @s sb_q12 matches 1 run tellraw @s {"text":"[Misiones] Aun no completas: Magnate del Cielo (Reune 2000 SkyCoins).","color":"red"}
execute unless score @s sb_q12 matches 1 run return 0
scoreboard players set @s sb_q12 2
scoreboard players add @s sb_coins 500
scoreboard players add @s sb_quests_done 1
scoreboard players add @s sb_level 1
tellraw @s {"text":"[MISION COMPLETADA] Magnate del Cielo! +500 SkyCoins y +1 Nivel de Isla.","color":"green","bold":true}
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.9 1
function skyblock:quests/rank_update
