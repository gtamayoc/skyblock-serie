execute if score @s sb_coins matches ..249 run tellraw @s {"text":"[Tienda] Necesitas 250 SkyCoins.","color":"red"}
execute if score @s sb_coins matches ..249 run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1
execute if score @s sb_coins matches ..249 run return 0
scoreboard players remove @s sb_coins 250
give @s minecraft:cow_spawn_egg 1
tellraw @s {"text":"[Tienda] Compraste Huevo de Vaca por 250 SkyCoins.","color":"green"}
playsound minecraft:entity.item.pickup master @s ~ ~ ~ 0.9 1.1
