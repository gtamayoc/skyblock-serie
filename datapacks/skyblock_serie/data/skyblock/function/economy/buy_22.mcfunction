execute if score @s sb_coins matches ..79 run tellraw @s {"text":"[Tienda] Necesitas 80 SkyCoins.","color":"red"}
execute if score @s sb_coins matches ..79 run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1
execute if score @s sb_coins matches ..79 run return 0
scoreboard players remove @s sb_coins 80
give @s minecraft:ice 1
tellraw @s {"text":"[Tienda] Compraste Bloque de Hielo por 80 SkyCoins.","color":"green"}
playsound minecraft:entity.item.pickup master @s ~ ~ ~ 0.9 1.1
