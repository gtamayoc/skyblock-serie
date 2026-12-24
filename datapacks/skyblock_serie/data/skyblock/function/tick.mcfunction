# Skyblock Serie - Main Tick Loop
function skyblock:ui/trigger_router
execute as @a[tag=!sb_joined] at @s run function skyblock:player_join
execute as @a[scores={sb_home_cd=1..}] run scoreboard players remove @s sb_home_cd 1
execute if score #gold sb_gold_rush matches 1.. run function skyblock:events/gold_rush_tick
execute if score #trader sb_trader_timer matches 1.. run function skyblock:events/trader_tick
execute if score #raid_alive sb_state matches 1 run function skyblock:events/raid_tick
execute if score #cid sb_challenge_id matches 1.. run function skyblock:series/challenge_tick
function skyblock:events/scheduler
scoreboard players add #sec_tick sb_state 1
execute if score #sec_tick sb_state matches 20.. run function skyblock:tick_second
