scoreboard players set #mins_left sb_tmp 0
execute if score #timer sb_event_timer matches 1.. run scoreboard players operation #mins_left sb_tmp = #timer sb_event_timer
execute if score #timer sb_event_timer matches 1.. run scoreboard players add #mins_left sb_tmp 1199
scoreboard players set #div1200 sb_tmp2 1200
execute if score #timer sb_event_timer matches 1.. run scoreboard players operation #mins_left sb_tmp /= #div1200 sb_tmp2
scoreboard players operation Dia sb_sidebar = #day sb_day
scoreboard players operation SkyCoins sb_sidebar = @p sb_coins
scoreboard players operation Nivel_Isla sb_sidebar = @p sb_level
scoreboard players operation Misiones sb_sidebar = @p sb_quests_done
scoreboard players operation Muertes sb_sidebar = @p sb_deaths
scoreboard players operation Evento_min sb_sidebar = #mins_left sb_tmp
execute if score #paused sb_event_paused matches 1 run scoreboard players display name Evento_min sb_sidebar {"text":"Evento (Pausa)","color":"gray"}
execute unless score #paused sb_event_paused matches 1 run scoreboard players display name Evento_min sb_sidebar {"text":"Prox. Evento (min)","color":"light_purple"}
execute if entity @a[scores={sb_hud_off=1}] run scoreboard objectives setdisplay sidebar
execute unless entity @a[scores={sb_hud_off=1}] run scoreboard objectives setdisplay sidebar sb_sidebar
