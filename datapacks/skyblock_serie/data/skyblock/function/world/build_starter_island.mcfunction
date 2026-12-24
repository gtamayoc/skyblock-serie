# Starter Island at (0, 64, 0) - Classic Expanded Skyblock
execute in minecraft:overworld run fill -3 64 -3 3 64 3 minecraft:grass_block
execute in minecraft:overworld run fill -3 63 -3 3 63 3 minecraft:dirt
execute in minecraft:overworld run fill -2 62 -2 2 62 2 minecraft:stone
execute in minecraft:overworld run fill -1 61 -1 1 61 1 minecraft:cobblestone
execute in minecraft:overworld run setblock 0 60 0 minecraft:bedrock
execute in minecraft:overworld run fill -2 65 -2 -2 69 -2 minecraft:oak_log
execute in minecraft:overworld run fill -4 68 -4 0 69 0 minecraft:oak_leaves[persistent=false] replace minecraft:air
execute in minecraft:overworld run fill -3 70 -3 -1 70 -1 minecraft:oak_leaves[persistent=false] replace minecraft:air
execute in minecraft:overworld run setblock -2 71 -2 minecraft:oak_leaves[persistent=false]
execute in minecraft:overworld run setblock 2 65 0 minecraft:chest[facing=west]{LootTable:"skyblock:chests/starter_chest"}
execute in minecraft:overworld run setblock 0 65 2 minecraft:oxeye_daisy
execute in minecraft:overworld run setblock 2 65 2 minecraft:torch
execute in minecraft:overworld run setworldspawn 0 65 0
