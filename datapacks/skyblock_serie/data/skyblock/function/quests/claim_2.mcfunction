execute if score @s sb_q2 matches 2 run tellraw @s {"text":"[Misiones] Ya reclamaste: Lenador.","color":"gray"}
execute if score @s sb_q2 matches 2 run return 0
execute unless score @s sb_q2 matches 1 run tellraw @s {"text":"[Misiones] Aun no completas: Lenador (Tala 16 troncos de roble).","color":"red"}
execute unless score @s sb_q2 matches 1 run return 0
scoreboard players set @s sb_q2 2
scoreboard players add @s sb_coins 80
scoreboard players add @s sb_quests_done 1
scoreboard players add @s sb_level 1
tellraw @s {"text":"[MISION COMPLETADA] Lenador! +80 SkyCoins y +1 Nivel de Isla.","color":"green","bold":true}
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.9 1
function skyblock:quests/rank_update
