execute if score @s sb_coins matches ..199 run tellraw @s {"text":"[Tienda] Necesitas 200 SkyCoins.","color":"red"}
execute if score @s sb_coins matches ..199 run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1
execute if score @s sb_coins matches ..199 run return 0
scoreboard players remove @s sb_coins 200
give @s minecraft:sheep_spawn_egg 1
tellraw @s {"text":"[Tienda] Compraste Huevo de Oveja por 200 SkyCoins.","color":"green"}
playsound minecraft:entity.item.pickup master @s ~ ~ ~ 0.9 1.1
