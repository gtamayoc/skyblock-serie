execute if score @s sb_coins matches ..799 run tellraw @s {"text":"[Tienda] Necesitas 800 SkyCoins.","color":"red"}
execute if score @s sb_coins matches ..799 run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1
execute if score @s sb_coins matches ..799 run return 0
scoreboard players remove @s sb_coins 800
give @s minecraft:netherite_upgrade_smithing_template 1
tellraw @s {"text":"[Tienda] Compraste Plantilla Netherita por 800 SkyCoins.","color":"green"}
playsound minecraft:entity.item.pickup master @s ~ ~ ~ 0.9 1.1
