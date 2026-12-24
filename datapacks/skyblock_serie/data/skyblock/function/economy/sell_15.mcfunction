execute store result score @s sb_tmp run clear @s minecraft:iron_ingot 0
execute if score @s sb_tmp matches ..7 run tellraw @s {"text":"[Tienda] Necesitas 8 Lingotes de Hierro para vender.","color":"red"}
execute if score @s sb_tmp matches ..7 run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1
execute if score @s sb_tmp matches ..7 run return 0
clear @s minecraft:iron_ingot 8
execute unless score #gold sb_gold_rush matches 1.. run scoreboard players add @s sb_coins 40
execute if score #gold sb_gold_rush matches 1.. run scoreboard players add @s sb_coins 60
execute unless score #gold sb_gold_rush matches 1.. run tellraw @s {"text":"[Tienda] Vendiste 8 Lingotes de Hierro por +40 SkyCoins.","color":"green"}
execute if score #gold sb_gold_rush matches 1.. run tellraw @s {"text":"[Fiebre de Oro] Vendiste 8 Lingotes de Hierro por +60 SkyCoins (+50%)!","color":"gold"}
execute if score #daily sb_daily_id matches 4 run scoreboard players add @s sb_daily_prog 1
playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ 0.9 1.2
