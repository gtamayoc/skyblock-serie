execute if score #world_init sb_state matches 1 run return 0
scoreboard players set #world_init sb_state 1
function skyblock:world/build_starter_island
execute in minecraft:overworld run forceload add 48 -16 72 16
execute in minecraft:overworld run forceload add -72 16 -48 40
execute in minecraft:overworld run forceload add -16 -80 16 -48
execute in minecraft:overworld run forceload add -72 -72 -40 -40
execute in minecraft:overworld run forceload add 40 40 72 72
execute in minecraft:overworld run forceload add -16 90 16 120
execute in minecraft:overworld run forceload add 130 -150 160 -120
execute in minecraft:the_nether run forceload add -64 -32 64 72
schedule function skyblock:world/build_far_islands 40t
