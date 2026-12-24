execute if score @s sb_q11 matches 2 run tellraw @s {"text":"[Misiones] Ya reclamaste: Mata Dragones.","color":"gray"}
execute if score @s sb_q11 matches 2 run return 0
execute unless score @s sb_q11 matches 1 run tellraw @s {"text":"[Misiones] Aun no completas: Mata Dragones (Derrota al Ender Dragon).","color":"red"}
execute unless score @s sb_q11 matches 1 run return 0
scoreboard players set @s sb_q11 2
scoreboard players add @s sb_coins 1000
scoreboard players add @s sb_quests_done 1
scoreboard players add @s sb_level 1
tellraw @s {"text":"[MISION COMPLETADA] Mata Dragones! +1000 SkyCoins y +1 Nivel de Isla.","color":"green","bold":true}
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 0.9 1
function skyblock:quests/rank_update
