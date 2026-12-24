execute if score @s sb_q8 matches 2 run tellraw @s {"text":"[Misiones] Ya reclamaste: Cazador de Blazes.","color":"gray"}
execute if score @s sb_q8 matches 2 run return 0
execute unless score @s sb_q8 matches 1 run tellraw @s {"text":"[Misiones] Aun no completas: Cazador de Blazes (Derrota 3 Blazes).","color":"red"}
execute unless score @s sb_q8 matches 1 run return 0
scoreboard players set @s sb_q8 2
scoreboard players add @s sb_coins 300
scoreboard players add @s sb_quests_done 1
scoreboard players add @s sb_level 1
tellraw @s {"text":"[MISION COMPLETADA] Cazador de Blazes! +300 SkyCoins y +1 Nivel de Isla.","color":"green","bold":true}
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.9 1
function skyblock:quests/rank_update
