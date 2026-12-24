function skyblock:util/next_rng
scoreboard players set #six sb_rng 6
scoreboard players operation #out sb_rng %= #six sb_rng
execute if score #out sb_rng matches 0 run function skyblock:events/roulette_0
execute if score #out sb_rng matches 1 run function skyblock:events/roulette_1
execute if score #out sb_rng matches 2 run function skyblock:events/roulette_2
execute if score #out sb_rng matches 3 run function skyblock:events/roulette_3
execute if score #out sb_rng matches 4 run function skyblock:events/roulette_4
execute if score #out sb_rng matches 5 run function skyblock:events/roulette_5
