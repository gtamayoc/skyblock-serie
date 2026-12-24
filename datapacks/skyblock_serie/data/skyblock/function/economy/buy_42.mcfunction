execute if score @s sb_coins matches ..599 run tellraw @s {"text":"[Tienda] Necesitas 600 SkyCoins.","color":"red"}
execute if score @s sb_coins matches ..599 run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1
execute if score @s sb_coins matches ..599 run return 0
scoreboard players remove @s sb_coins 600
give @s minecraft:wither_skeleton_skull 1
tellraw @s {"text":"[Tienda] Compraste Cabeza de Wither por 600 SkyCoins.","color":"green"}
playsound minecraft:entity.item.pickup master @s ~ ~ ~ 0.9 1.1
