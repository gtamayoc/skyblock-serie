execute if score #paused sb_event_paused matches 1 run return 0
scoreboard players remove #timer sb_event_timer 1
execute if score #timer sb_event_timer matches ..0 run function skyblock:events/trigger_random
