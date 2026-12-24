execute if score @s sb_daily_done matches 1 run tellraw @s {"text":"[Reto Diario] Ya reclamaste el reto de hoy.","color":"gray"}
execute if score @s sb_daily_done matches 1 run return 0
execute if score #daily sb_daily_id matches 1 if score @s sb_daily_prog matches ..15 run tellraw @s {"text":"[Reto Diario] Mina 16 adoquines hoy para reclamar.","color":"red"}
execute if score #daily sb_daily_id matches 1 if score @s sb_daily_prog matches ..15 run return 0
execute if score #daily sb_daily_id matches 2 if score @s sb_daily_prog matches ..2 run tellraw @s {"text":"[Reto Diario] Derrota 3 mobs hoy para reclamar.","color":"red"}
execute if score #daily sb_daily_id matches 2 if score @s sb_daily_prog matches ..2 run return 0
execute if score #daily sb_daily_id matches 3 if score @s sb_daily_prog matches ..7 run tellraw @s {"text":"[Reto Diario] Tala 8 troncos de roble hoy para reclamar.","color":"red"}
execute if score #daily sb_daily_id matches 3 if score @s sb_daily_prog matches ..7 run return 0
execute if score #daily sb_daily_id matches 4 if score @s sb_daily_prog matches ..0 run tellraw @s {"text":"[Reto Diario] Haz al menos 1 venta en la tienda hoy para reclamar.","color":"red"}
execute if score #daily sb_daily_id matches 4 if score @s sb_daily_prog matches ..0 run return 0
scoreboard players set @s sb_daily_done 1
scoreboard players add @s sb_coins 120
tellraw @s {"text":"[Reto Diario] Recompensa reclamada: +120 SkyCoins!","color":"green","bold":true}
playsound minecraft:entity.experience_orb.pickup master @s ~ ~ ~ 1 1.3
