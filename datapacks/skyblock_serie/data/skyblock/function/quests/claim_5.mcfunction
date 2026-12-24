execute if score @s sb_q5 matches 2 run tellraw @s {"text":"[Misiones] Ya reclamaste: Explorador de la Jungla.","color":"gray"}
execute if score @s sb_q5 matches 2 run return 0
execute unless score @s sb_q5 matches 1 run tellraw @s {"text":"[Misiones] Aun no completas: Explorador de la Jungla (Visita la Isla de la Jungla).","color":"red"}
execute unless score @s sb_q5 matches 1 run return 0
scoreboard players set @s sb_q5 2
scoreboard players add @s sb_coins 150
scoreboard players add @s sb_quests_done 1
scoreboard players add @s sb_level 1
tellraw @s {"text":"[MISION COMPLETADA] Explorador de la Jungla! +150 SkyCoins y +1 Nivel de Isla.","color":"green","bold":true}
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.9 1
function skyblock:quests/rank_update
