scoreboard players remove #gold sb_gold_rush 1
execute store result bossbar skyblock:event_bar value run scoreboard players get #gold sb_gold_rush
execute at @a run particle minecraft:happy_villager ~ ~1.5 ~ 0.8 0.5 0.8 0.05 1
execute if score #gold sb_gold_rush matches ..0 run bossbar set skyblock:event_bar visible false
execute if score #gold sb_gold_rush matches ..0 run tellraw @a {"text":"[EVENTO] La Fiebre de Oro ha terminado.","color":"gray"}
