scoreboard players operation #last_day sb_last_day = #day sb_day
scoreboard players add #daily sb_daily_id 1
execute if score #daily sb_daily_id matches 5.. run scoreboard players set #daily sb_daily_id 1
execute as @a run function skyblock:quests/daily_snapshot
execute if score #daily sb_daily_id matches 1 run tellraw @a {"text":"[Reto Diario] Hoy: Mina 16 adoquines y reclama +120 SkyCoins!","color":"gold"}
execute if score #daily sb_daily_id matches 2 run tellraw @a {"text":"[Reto Diario] Hoy: Derrota 3 mobs y reclama +120 SkyCoins!","color":"gold"}
execute if score #daily sb_daily_id matches 3 run tellraw @a {"text":"[Reto Diario] Hoy: Tala 8 troncos de roble y reclama +120 SkyCoins!","color":"gold"}
execute if score #daily sb_daily_id matches 4 run tellraw @a {"text":"[Reto Diario] Hoy: Haz 1 venta en la tienda y reclama +120 SkyCoins!","color":"gold"}
