# 4 Floating Nether Skyblock Islands
execute in minecraft:the_nether run fill -4 64 -4 4 64 4 minecraft:netherrack
execute in minecraft:the_nether run fill -3 62 -3 3 63 3 minecraft:netherrack
execute in minecraft:the_nether run fill -2 61 -2 2 61 2 minecraft:basalt
execute in minecraft:the_nether run setblock 0 60 0 minecraft:bedrock
execute in minecraft:the_nether run setblock -3 64 -3 minecraft:glowstone
execute in minecraft:the_nether run setblock 3 64 -3 minecraft:nether_quartz_ore
execute in minecraft:the_nether run setblock 3 64 3 minecraft:nether_gold_ore
execute in minecraft:the_nether run fill -1 65 0 2 69 0 minecraft:obsidian
execute in minecraft:the_nether run fill 0 66 0 1 68 0 minecraft:nether_portal[axis=x]
execute in minecraft:the_nether run setblock -3 65 2 minecraft:chest[facing=east]{LootTable:"skyblock:chests/nether_hub"}
execute in minecraft:the_nether run fillbiome 36 56 -10 45 86 10 minecraft:crimson_forest
execute in minecraft:the_nether run fillbiome 46 56 -10 54 86 10 minecraft:warped_forest
execute in minecraft:the_nether run fill 40 66 -5 45 66 5 minecraft:crimson_nylium
execute in minecraft:the_nether run fill 46 66 -5 50 66 5 minecraft:warped_nylium
execute in minecraft:the_nether run fill 40 64 -5 50 65 5 minecraft:netherrack
execute in minecraft:the_nether run setblock 45 63 0 minecraft:bedrock
execute in minecraft:the_nether run fill 42 67 -2 42 71 -2 minecraft:crimson_stem
execute in minecraft:the_nether run fill 41 70 -3 43 72 -1 minecraft:nether_wart_block replace minecraft:air
execute in minecraft:the_nether run setblock 42 70 -1 minecraft:shroomlight
execute in minecraft:the_nether run fill 48 67 2 48 71 2 minecraft:warped_stem
execute in minecraft:the_nether run fill 47 70 1 49 72 3 minecraft:warped_wart_block replace minecraft:air
execute in minecraft:the_nether run setblock 48 70 1 minecraft:shroomlight
execute in minecraft:the_nether run fill -56 68 -26 -44 68 -14 minecraft:nether_bricks
execute in minecraft:the_nether run fill -55 66 -25 -45 67 -15 minecraft:nether_bricks
execute in minecraft:the_nether run setblock -50 65 -20 minecraft:bedrock
execute in minecraft:the_nether run fill -56 69 -26 -44 69 -26 minecraft:nether_brick_fence
execute in minecraft:the_nether run fill -56 69 -14 -44 69 -14 minecraft:nether_brick_fence
execute in minecraft:the_nether run fill -54 68 -24 -52 68 -22 minecraft:soul_sand
execute in minecraft:the_nether run fill -54 69 -24 -52 69 -22 minecraft:nether_wart[age=3]
execute in minecraft:the_nether run setblock -50 69 -20 minecraft:spawner{SpawnData:{entity:{id:"minecraft:blaze"}},SpawnPotentials:[{weight:1,data:{entity:{id:"minecraft:blaze"}}}]}
execute in minecraft:the_nether run setblock -46 69 -18 minecraft:chest[facing=west]{LootTable:"skyblock:chests/nether_fortress"}
execute in minecraft:the_nether run fill -5 70 50 5 70 60 minecraft:polished_blackstone_bricks
execute in minecraft:the_nether run fill -4 68 51 4 69 59 minecraft:blackstone
execute in minecraft:the_nether run setblock 0 67 55 minecraft:bedrock
execute in minecraft:the_nether run setblock -3 70 52 minecraft:gilded_blackstone
execute in minecraft:the_nether run setblock 3 70 58 minecraft:gilded_blackstone
execute in minecraft:the_nether run setblock 0 69 55 minecraft:gold_block
execute in minecraft:the_nether run setblock -1 69 55 minecraft:gold_block
execute in minecraft:the_nether run setblock 1 69 55 minecraft:ancient_debris
execute in minecraft:the_nether run setblock 0 69 56 minecraft:ancient_debris
execute in minecraft:the_nether run fill -5 71 50 -5 74 50 minecraft:blackstone_wall
execute in minecraft:the_nether run fill 5 71 50 5 74 50 minecraft:blackstone_wall
execute in minecraft:the_nether run fill -5 71 60 -5 74 60 minecraft:blackstone_wall
execute in minecraft:the_nether run fill 5 71 60 5 74 60 minecraft:blackstone_wall
execute in minecraft:the_nether run setblock 0 71 58 minecraft:chest[facing=north]{LootTable:"skyblock:chests/nether_bastion"}
