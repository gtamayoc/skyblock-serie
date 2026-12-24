execute if score @s sb_coins matches ..299 run tellraw @s {"text":"[Tienda] Necesitas 300 SkyCoins.","color":"red"}
execute if score @s sb_coins matches ..299 run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1
execute if score @s sb_coins matches ..299 run return 0
scoreboard players remove @s sb_coins 300
give @s minecraft:sponge 1
tellraw @s {"text":"[Tienda] Compraste Esponja por 300 SkyCoins.","color":"green"}
playsound minecraft:entity.item.pickup master @s ~ ~ ~ 0.9 1.1
