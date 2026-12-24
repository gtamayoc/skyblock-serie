# Compute real day number from total gametime (24000 ticks per day, starting at Day 1)
execute store result score #gt sb_tmp run time query gametime
scoreboard players set #div24000 sb_tmp2 24000
scoreboard players operation #day sb_day = #gt sb_tmp
scoreboard players operation #day sb_day /= #div24000 sb_tmp2
scoreboard players add #day sb_day 1
