function skyblock:util/next_rng
scoreboard players set #three sb_rng 3
scoreboard players operation #out sb_rng %= #three sb_rng
execute if score #out sb_rng matches 0 run function skyblock:series/troll_chickens
execute if score #out sb_rng matches 1 run function skyblock:series/troll_spook
execute if score #out sb_rng matches 2 run function skyblock:series/troll_confetti
