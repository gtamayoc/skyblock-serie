execute store result score @s sb_tmp run clear @s minecraft:cobblestone 0
execute if score @s sb_tmp matches ..63 run tellraw @s {"text":"[Tienda] Necesitas 64 Adoquines para vender.","color":"red"}
execute if score @s sb_tmp matches ..63 run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1
execute if score @s sb_tmp matches ..63 run return 0
clear @s minecraft:cobblestone 64
execute unless score #gold sb_gold_rush matches 1.. run scoreboard players add @s sb_coins 15
execute if score #gold sb_gold_rush matches 1.. run scoreboard players add @s sb_coins 22
execute unless score #gold sb_gold_rush matches 1.. run tellraw @s {"text":"[Tienda] Vendiste 64 Adoquines por +15 SkyCoins.","color":"green"}
execute if score #gold sb_gold_rush matches 1.. run tellraw @s {"text":"[Fiebre de Oro] Vendiste 64 Adoquines por +22 SkyCoins (+50%)!","color":"gold"}
execute if score #daily sb_daily_id matches 4 run scoreboard players add @s sb_daily_prog 1
playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ 0.9 1.2
