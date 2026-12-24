# Simple deterministic LCG PRNG -> #out sb_rng in [0, 32767]
scoreboard players set #a sb_rng 11035
scoreboard players set #c sb_rng 12345
scoreboard players set #m sb_rng 32768
scoreboard players operation #seed sb_rng *= #a sb_rng
scoreboard players operation #seed sb_rng += #c sb_rng
scoreboard players operation #seed sb_rng %= #m sb_rng
execute if score #seed sb_rng matches ..-1 run scoreboard players operation #seed sb_rng += #m sb_rng
scoreboard players operation #out sb_rng = #seed sb_rng
