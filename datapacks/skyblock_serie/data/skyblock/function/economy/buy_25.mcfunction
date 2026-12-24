execute if score @s sb_coins matches ..59 run tellraw @s {"text":"[Tienda] Necesitas 60 SkyCoins.","color":"red"}
execute if score @s sb_coins matches ..59 run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1
execute if score @s sb_coins matches ..59 run return 0
scoreboard players remove @s sb_coins 60
give @s minecraft:gravel 16
tellraw @s {"text":"[Tienda] Compraste 16 Grava por 60 SkyCoins.","color":"green"}
playsound minecraft:entity.item.pickup master @s ~ ~ ~ 0.9 1.1
