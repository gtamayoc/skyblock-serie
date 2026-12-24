# Safe Supply Drop near player, fallback to starter island (3, 65, 0)
execute unless block ~2 ~-1 ~ minecraft:air run setblock ~2 ~ ~ minecraft:chest{LootTable:"skyblock:chests/supply_drop"}
execute if block ~2 ~-1 ~ minecraft:air in minecraft:overworld run setblock 3 65 0 minecraft:chest{LootTable:"skyblock:chests/supply_drop"}
particle minecraft:totem_of_undying ~2 ~1 ~ 0.6 0.8 0.6 0.1 40
playsound minecraft:entity.firework_rocket.launch master @a ~ ~ ~ 1 1
title @a title {"text":"SUPPLY DROP","color":"gold","bold":true}
title @a subtitle {"text":"Cofre de suministros recibido","color":"yellow"}
tellraw @a {"text":"[EVENTO] Cayo un Supply Drop! Revisa tu isla (o X=3 Y=65 Z=0).","color":"gold","bold":true}
