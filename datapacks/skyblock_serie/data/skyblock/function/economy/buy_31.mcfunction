execute if score @s sb_coins matches ..149 run tellraw @s {"text":"[Tienda] Necesitas 150 SkyCoins.","color":"red"}
execute if score @s sb_coins matches ..149 run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1
execute if score @s sb_coins matches ..149 run return 0
scoreboard players remove @s sb_coins 150
give @s minecraft:chicken_spawn_egg 1
tellraw @s {"text":"[Tienda] Compraste Huevo de Gallina por 150 SkyCoins.","color":"green"}
playsound minecraft:entity.item.pickup master @s ~ ~ ~ 0.9 1.1
