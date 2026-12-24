execute store result score #mins_left sb_tmp run scoreboard players get #timer sb_event_timer
scoreboard players set #div1200 sb_tmp2 1200
scoreboard players operation #mins_left sb_tmp /= #div1200 sb_tmp2
scoreboard players operation #cur_coins sb_tmp2 = @p sb_coins
scoreboard players operation #cur_lvl sb_tmp2 = @p sb_level
scoreboard players reset * sb_sidebar
scoreboard players operation Day sb_sidebar = #day sb_day
scoreboard players operation SkyCoins sb_sidebar = @p sb_coins
scoreboard players operation Nivel_Isla sb_sidebar = @p sb_level
scoreboard players operation Misiones sb_sidebar = @p sb_quests_done
scoreboard players operation Muertes sb_sidebar = @p sb_deaths
scoreboard players operation Prox_Evt_m sb_sidebar = #mins_left sb_tmp
execute if entity @a[scores={sb_hud_off=1}] run scoreboard objectives setdisplay sidebar
execute unless entity @a[scores={sb_hud_off=1}] run scoreboard objectives setdisplay sidebar sb_sidebar
