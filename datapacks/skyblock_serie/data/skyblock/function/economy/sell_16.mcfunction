execute store result score @s sb_tmp run clear @s minecraft:diamond 0
execute if score @s sb_tmp matches ..0 run tellraw @s {"text":"[Tienda] Necesitas 1 Diamante para vender.","color":"red"}
execute if score @s sb_tmp matches ..0 run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1
execute if score @s sb_tmp matches ..0 run return 0
clear @s minecraft:diamond 1
execute unless score #gold sb_gold_rush matches 1.. run scoreboard players add @s sb_coins 100
execute if score #gold sb_gold_rush matches 1.. run scoreboard players add @s sb_coins 150
execute unless score #gold sb_gold_rush matches 1.. run tellraw @s {"text":"[Tienda] Vendiste 1 Diamante por +100 SkyCoins.","color":"green"}
execute if score #gold sb_gold_rush matches 1.. run tellraw @s {"text":"[Fiebre de Oro] Vendiste 1 Diamante por +150 SkyCoins (+50%)!","color":"gold"}
execute if score #daily sb_daily_id matches 4 run scoreboard players add @s sb_daily_prog 1
playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ 0.9 1.2
