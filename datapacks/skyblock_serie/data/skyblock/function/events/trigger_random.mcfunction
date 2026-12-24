function skyblock:util/next_rng
scoreboard players set #span sb_rng 6001
scoreboard players operation #out sb_rng %= #span sb_rng
scoreboard players set #timer sb_event_timer 18000
scoreboard players operation #timer sb_event_timer += #out sb_rng
function skyblock:util/next_rng
scoreboard players set #five sb_rng 5
scoreboard players operation #out sb_rng %= #five sb_rng
scoreboard players add #out sb_rng 1
execute as @p at @s if score #out sb_rng matches 1 run function skyblock:events/start_supply_drop
execute as @p at @s if score #out sb_rng matches 2 run function skyblock:events/start_epic_trader
execute as @p at @s if score #out sb_rng matches 3 run function skyblock:events/start_mini_raid
execute as @p at @s if score #out sb_rng matches 4 run function skyblock:events/start_gold_rush
execute as @p at @s if score #out sb_rng matches 5 run function skyblock:events/start_roulette
