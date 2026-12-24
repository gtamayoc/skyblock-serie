execute if score @s sb_coins matches ..199 run tellraw @s {"text":"[Tienda] Necesitas 200 SkyCoins.","color":"red"}
execute if score @s sb_coins matches ..199 run playsound minecraft:entity.villager.no master @s ~ ~ ~ 0.8 1
execute if score @s sb_coins matches ..199 run return 0
scoreboard players remove @s sb_coins 200
function skyblock:events/start_roulette
