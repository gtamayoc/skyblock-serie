# Skyblock Serie - Load Initialization (Minecraft 26.4.1)
scoreboard objectives add sb_state dummy
scoreboard objectives add sb_coins dummy
scoreboard objectives add sb_level dummy
scoreboard objectives add sb_rank dummy
scoreboard objectives add sb_day dummy
scoreboard objectives add sb_last_day dummy
scoreboard objectives add sb_deaths deathCount
scoreboard objectives add sb_quests_done dummy
scoreboard objectives add sb_daily_id dummy
scoreboard objectives add sb_daily_base dummy
scoreboard objectives add sb_daily_prog dummy
scoreboard objectives add sb_daily_done dummy
scoreboard objectives add sb_event_timer dummy
scoreboard objectives add sb_event_paused dummy
scoreboard objectives add sb_event_active dummy
scoreboard objectives add sb_event_left dummy
scoreboard objectives add sb_trader_timer dummy
scoreboard objectives add sb_gold_rush dummy
scoreboard objectives add sb_home_cd dummy
scoreboard objectives add sb_hud_off dummy
scoreboard objectives add sb_sidebar dummy
scoreboard objectives add sb_rng dummy
scoreboard objectives add sb_tmp dummy
scoreboard objectives add sb_tmp2 dummy
scoreboard objectives add sb_poll_active dummy
scoreboard objectives add sb_challenge_id dummy
scoreboard objectives add sb_challenge_t dummy
scoreboard objectives add sb_challenge_p dummy
scoreboard objectives add sb_dmg minecraft.custom:minecraft.damage_taken
scoreboard objectives add sb_kills totalKillCount
scoreboard objectives add sb_cobble minecraft.mined:minecraft.cobblestone
scoreboard objectives add sb_logs minecraft.mined:minecraft.oak_log
scoreboard objectives add sb_blaze_k minecraft.killed:minecraft.blaze
scoreboard objectives add sb_dragon_k minecraft.killed:minecraft.ender_dragon
scoreboard objectives add sb_raid_kills dummy
scoreboard objectives add sb_q1 dummy
scoreboard objectives add sb_q2 dummy
scoreboard objectives add sb_q3 dummy
scoreboard objectives add sb_q4 dummy
scoreboard objectives add sb_q5 dummy
scoreboard objectives add sb_q6 dummy
scoreboard objectives add sb_q7 dummy
scoreboard objectives add sb_q8 dummy
scoreboard objectives add sb_q9 dummy
scoreboard objectives add sb_q10 dummy
scoreboard objectives add sb_q11 dummy
scoreboard objectives add sb_q12 dummy
scoreboard objectives add sb_menu trigger
scoreboard objectives add sb_shop trigger
scoreboard objectives add sb_quest trigger
scoreboard objectives add sb_event trigger
scoreboard objectives add sb_home trigger
scoreboard objectives add sb_hud trigger
scoreboard objectives add sb_book trigger
scoreboard objectives modify sb_sidebar displayname {"text":"Skyblock Serie","color":"gold","bold":true}
scoreboard objectives setdisplay sidebar sb_sidebar
scoreboard players reset * sb_sidebar
scoreboard players display name Dia sb_sidebar {"text":"Dia","color":"yellow"}
scoreboard players display name SkyCoins sb_sidebar {"text":"SkyCoins","color":"gold"}
scoreboard players display name Nivel_Isla sb_sidebar {"text":"Nivel Isla","color":"aqua"}
scoreboard players display name Misiones sb_sidebar {"text":"Misiones","color":"green"}
scoreboard players display name Muertes sb_sidebar {"text":"Muertes","color":"red"}
scoreboard players display name Evento_min sb_sidebar {"text":"Prox. Evento (min)","color":"light_purple"}
team add sb_r0
team modify sb_r0 prefix {"text":"[Novato] ","color":"gray"}
team modify sb_r0 color gray
team add sb_r1
team modify sb_r1 prefix {"text":"[Colono] ","color":"green"}
team modify sb_r1 color green
team add sb_r2
team modify sb_r2 prefix {"text":"[Arquitecto] ","color":"aqua"}
team modify sb_r2 color aqua
team add sb_r3
team modify sb_r3 prefix {"text":"[Conquistador] ","color":"light_purple"}
team modify sb_r3 color light_purple
team add sb_r4
team modify sb_r4 prefix {"text":"[Leyenda] ","color":"gold","bold":true}
team modify sb_r4 color gold
bossbar add skyblock:event_bar {"text":"Evento","color":"yellow"}
bossbar set skyblock:event_bar visible false
bossbar set skyblock:event_bar max 100
bossbar set skyblock:event_bar value 0
bossbar set skyblock:event_bar players @a
execute unless score #rng_init sb_state matches 1 run scoreboard players set #seed sb_rng 1357911
execute unless score #rng_init sb_state matches 1 run scoreboard players set #rng_init sb_state 1
execute unless score #paused sb_event_paused matches 0..1 run scoreboard players set #paused sb_event_paused 0
execute unless score #timer sb_event_timer matches 1.. run scoreboard players set #timer sb_event_timer 19200
execute unless score #daily sb_daily_id matches 1..4 run scoreboard players set #daily sb_daily_id 1
function skyblock:util/update_day
execute unless score #last_day sb_last_day matches 1.. run scoreboard players operation #last_day sb_last_day = #day sb_day
execute if score #last_day sb_last_day > #day sb_day run scoreboard players operation #last_day sb_last_day = #day sb_day
execute unless score #daily_v2 sb_state matches 1 run scoreboard players set #daily_v2 sb_state 1
execute unless score #daily_v2 sb_state matches 2 as @a run function skyblock:quests/daily_snapshot
scoreboard players set #daily_v2 sb_state 2
function skyblock:world/ensure_init
