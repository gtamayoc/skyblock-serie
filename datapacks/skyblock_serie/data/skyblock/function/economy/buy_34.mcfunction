execute if score @s sb_coins matches ..499 run tellraw @s {"text":"[Tienda] Necesitas 500 SkyCoins.","color":"red"}
execute if score @s sb_coins matches ..499 run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1
execute if score @s sb_coins matches ..499 run return 0
scoreboard players remove @s sb_coins 500
give @s minecraft:villager_spawn_egg 1
tellraw @s {"text":"[Tienda] Compraste Huevo de Aldeano por 500 SkyCoins.","color":"green"}
playsound minecraft:entity.item.pickup master @s ~ ~ ~ 0.9 1.1
