# 6 Thematic Overworld Floating Islands
execute in minecraft:overworld run fillbiome 50 54 -10 70 84 10 minecraft:desert
execute in minecraft:overworld run fill 56 64 -4 64 64 4 minecraft:sand
execute in minecraft:overworld run fill 56 62 -4 64 63 4 minecraft:sandstone
execute in minecraft:overworld run fill 58 60 -2 62 61 2 minecraft:sandstone
execute in minecraft:overworld run setblock 60 59 0 minecraft:bedrock
execute in minecraft:overworld run setblock 58 65 -2 minecraft:cactus
execute in minecraft:overworld run setblock 58 66 -2 minecraft:cactus
execute in minecraft:overworld run setblock 58 67 -2 minecraft:cactus
execute in minecraft:overworld run setblock 62 64 2 minecraft:water
execute in minecraft:overworld run setblock 63 65 2 minecraft:sugar_cane
execute in minecraft:overworld run setblock 63 66 2 minecraft:sugar_cane
execute in minecraft:overworld run fill 59 65 -3 61 65 -1 minecraft:chiseled_sandstone
execute in minecraft:overworld run setblock 60 66 -2 minecraft:cut_sandstone
execute in minecraft:overworld run setblock 60 65 0 minecraft:chest[facing=west]{LootTable:"skyblock:chests/island_desert"}
execute in minecraft:overworld run fillbiome -70 58 15 -50 92 35 minecraft:jungle
execute in minecraft:overworld run fill -64 68 21 -56 68 29 minecraft:grass_block
execute in minecraft:overworld run fill -64 66 21 -56 67 29 minecraft:dirt
execute in minecraft:overworld run fill -62 64 23 -58 65 27 minecraft:stone
execute in minecraft:overworld run setblock -60 63 25 minecraft:bedrock
execute in minecraft:overworld run fill -61 69 24 -61 75 24 minecraft:jungle_log
execute in minecraft:overworld run fill -63 74 22 -59 75 26 minecraft:jungle_leaves[persistent=false] replace minecraft:air
execute in minecraft:overworld run fill -62 76 23 -60 76 25 minecraft:jungle_leaves[persistent=false] replace minecraft:air
execute in minecraft:overworld run setblock -60 71 24 minecraft:cocoa[age=2,facing=west]
execute in minecraft:overworld run setblock -63 69 27 minecraft:bamboo
execute in minecraft:overworld run setblock -63 70 27 minecraft:bamboo
execute in minecraft:overworld run setblock -57 69 27 minecraft:melon
execute in minecraft:overworld run setblock -58 69 23 minecraft:chest[facing=east]{LootTable:"skyblock:chests/island_jungle"}
execute in minecraft:overworld run fillbiome -10 62 -75 10 95 -55 minecraft:snowy_taiga
execute in minecraft:overworld run fill -4 72 -69 4 72 -61 minecraft:snow_block
execute in minecraft:overworld run fill -4 70 -69 4 71 -61 minecraft:dirt
execute in minecraft:overworld run fill -2 68 -67 2 69 -63 minecraft:stone
execute in minecraft:overworld run fill -1 71 -63 1 71 -62 minecraft:blue_ice
execute in minecraft:overworld run setblock 0 67 -65 minecraft:bedrock
execute in minecraft:overworld run fill -2 73 -67 -2 78 -67 minecraft:spruce_log
execute in minecraft:overworld run fill -4 75 -69 0 75 -65 minecraft:spruce_leaves[persistent=false] replace minecraft:air
execute in minecraft:overworld run fill -3 77 -68 -1 77 -66 minecraft:spruce_leaves[persistent=false] replace minecraft:air
execute in minecraft:overworld run setblock -2 79 -67 minecraft:spruce_leaves[persistent=false]
execute in minecraft:overworld run setblock 2 73 -63 minecraft:sweet_berry_bush[age=3]
execute in minecraft:overworld run setblock 2 73 -67 minecraft:spruce_fence
execute in minecraft:overworld run setblock 2 74 -67 minecraft:lantern
execute in minecraft:overworld run setblock 0 73 -65 minecraft:chest[facing=south]{LootTable:"skyblock:chests/island_snow"}
execute in minecraft:overworld run fillbiome -65 52 -65 -45 84 -45 minecraft:swamp
execute in minecraft:overworld run fill -59 62 -59 -51 62 -51 minecraft:mud
execute in minecraft:overworld run fill -59 60 -59 -51 61 -51 minecraft:dirt
execute in minecraft:overworld run fill -57 58 -57 -53 59 -53 minecraft:stone
execute in minecraft:overworld run fill -54 62 -56 -52 62 -54 minecraft:water
execute in minecraft:overworld run setblock -53 63 -55 minecraft:lily_pad
execute in minecraft:overworld run setblock -55 57 -55 minecraft:bedrock
execute in minecraft:overworld run fill -57 63 -57 -57 67 -57 minecraft:oak_log
execute in minecraft:overworld run fill -59 66 -59 -55 67 -55 minecraft:oak_leaves[persistent=false] replace minecraft:air
execute in minecraft:overworld run setblock -55 63 -53 minecraft:cauldron
execute in minecraft:overworld run setblock -58 63 -53 minecraft:slime_block
execute in minecraft:overworld run setblock -56 63 -58 minecraft:red_mushroom
execute in minecraft:overworld run setblock -55 63 -55 minecraft:chest[facing=south]{LootTable:"skyblock:chests/island_swamp"}
execute in minecraft:overworld run fillbiome 45 50 45 65 82 65 minecraft:mushroom_fields
execute in minecraft:overworld run fill 51 60 51 59 60 59 minecraft:mycelium
execute in minecraft:overworld run fill 51 57 51 59 59 59 minecraft:stone
execute in minecraft:overworld run fill 53 55 53 57 56 57 minecraft:deepslate
execute in minecraft:overworld run setblock 55 54 55 minecraft:bedrock
execute in minecraft:overworld run setblock 54 58 54 minecraft:coal_ore
execute in minecraft:overworld run setblock 56 58 54 minecraft:iron_ore
execute in minecraft:overworld run setblock 54 58 56 minecraft:copper_ore
execute in minecraft:overworld run setblock 56 58 56 minecraft:gold_ore
execute in minecraft:overworld run setblock 55 57 55 minecraft:redstone_ore
execute in minecraft:overworld run setblock 55 56 55 minecraft:deepslate_diamond_ore
execute in minecraft:overworld run fill 53 61 53 53 64 53 minecraft:mushroom_stem
execute in minecraft:overworld run fill 51 64 51 55 65 55 minecraft:red_mushroom_block
execute in minecraft:overworld run setblock 57 61 57 minecraft:brown_mushroom
execute in minecraft:overworld run setblock 55 61 55 minecraft:chest[facing=north]{LootTable:"skyblock:chests/island_mushroom"}
execute in minecraft:overworld unless entity @e[type=minecraft:mooshroom,tag=sb_island_mob] run summon minecraft:mooshroom 56 61 53 {Tags:["sb_island_mob"]}
execute in minecraft:overworld unless entity @e[type=minecraft:mooshroom,x=52,y=61,z=57,distance=..8] run summon minecraft:mooshroom 53 61 57 {Tags:["sb_island_mob"]}
execute in minecraft:overworld run fillbiome -10 66 95 10 96 115 minecraft:stony_peaks
execute in minecraft:overworld run fill -5 76 100 5 76 110 minecraft:stone_bricks
execute in minecraft:overworld run fill -5 74 100 5 75 110 minecraft:deepslate_bricks
execute in minecraft:overworld run fill -3 72 102 3 73 108 minecraft:cobbled_deepslate
execute in minecraft:overworld run setblock 0 71 105 minecraft:bedrock
execute in minecraft:overworld run fill -5 77 100 -5 80 100 minecraft:chiseled_stone_bricks
execute in minecraft:overworld run fill 5 77 100 5 80 100 minecraft:chiseled_stone_bricks
execute in minecraft:overworld run fill -5 77 110 -5 80 110 minecraft:chiseled_stone_bricks
execute in minecraft:overworld run fill 5 77 110 5 80 110 minecraft:chiseled_stone_bricks
execute in minecraft:overworld run setblock -5 81 100 minecraft:soul_lantern
execute in minecraft:overworld run setblock 5 81 100 minecraft:soul_lantern
execute in minecraft:overworld run setblock -5 81 110 minecraft:soul_lantern
execute in minecraft:overworld run setblock 5 81 110 minecraft:soul_lantern
execute in minecraft:overworld run fill -2 77 109 2 77 109 minecraft:bookshelf
execute in minecraft:overworld run setblock -1 77 103 minecraft:end_portal_frame[facing=south,eye=false]
execute in minecraft:overworld run setblock 0 77 103 minecraft:end_portal_frame[facing=south,eye=false]
execute in minecraft:overworld run setblock 1 77 103 minecraft:end_portal_frame[facing=south,eye=false]
execute in minecraft:overworld run setblock -1 77 107 minecraft:end_portal_frame[facing=north,eye=false]
execute in minecraft:overworld run setblock 0 77 107 minecraft:end_portal_frame[facing=north,eye=false]
execute in minecraft:overworld run setblock 1 77 107 minecraft:end_portal_frame[facing=north,eye=false]
execute in minecraft:overworld run setblock -2 77 104 minecraft:end_portal_frame[facing=east,eye=false]
execute in minecraft:overworld run setblock -2 77 105 minecraft:end_portal_frame[facing=east,eye=false]
execute in minecraft:overworld run setblock -2 77 106 minecraft:end_portal_frame[facing=east,eye=false]
execute in minecraft:overworld run setblock 2 77 104 minecraft:end_portal_frame[facing=west,eye=false]
execute in minecraft:overworld run setblock 2 77 105 minecraft:end_portal_frame[facing=west,eye=false]
execute in minecraft:overworld run setblock 2 77 106 minecraft:end_portal_frame[facing=west,eye=false]
execute in minecraft:overworld run setblock 0 77 101 minecraft:chest[facing=north]{LootTable:"skyblock:chests/island_end"}
