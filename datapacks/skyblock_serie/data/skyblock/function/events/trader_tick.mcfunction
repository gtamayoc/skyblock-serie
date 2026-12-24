scoreboard players remove #trader sb_trader_timer 1
execute store result bossbar skyblock:event_bar value run scoreboard players get #trader sb_trader_timer
execute if score #trader sb_trader_timer matches ..0 run kill @e[tag=sb_epic_trader]
execute if score #trader sb_trader_timer matches ..0 run bossbar set skyblock:event_bar visible false
execute if score #trader sb_trader_timer matches ..0 run tellraw @a {"text":"[EVENTO] El Mercader Epico se ha marchado.","color":"gray"}
