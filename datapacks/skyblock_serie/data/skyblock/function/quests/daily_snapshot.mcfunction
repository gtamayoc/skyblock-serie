# Snapshot current stats as baseline for today's daily quest
execute if score #daily sb_daily_id matches 1 run scoreboard players operation @s sb_daily_base = @s sb_cobble
execute if score #daily sb_daily_id matches 2 run scoreboard players operation @s sb_daily_base = @s sb_kills
execute if score #daily sb_daily_id matches 3 run scoreboard players operation @s sb_daily_base = @s sb_logs
execute if score #daily sb_daily_id matches 4 run scoreboard players set @s sb_daily_base 0
scoreboard players set @s sb_daily_prog 0
scoreboard players set @s sb_daily_done 0
