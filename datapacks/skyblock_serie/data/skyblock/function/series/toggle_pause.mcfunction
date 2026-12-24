execute if score #paused sb_event_paused matches 1 run scoreboard players set #next sb_tmp 0
execute unless score #paused sb_event_paused matches 1 run scoreboard players set #next sb_tmp 1
scoreboard players operation #paused sb_event_paused = #next sb_tmp
execute if score #paused sb_event_paused matches 1 run tellraw @a {"text":"[Serie] Eventos automaticos PAUSADOS.","color":"yellow"}
execute if score #paused sb_event_paused matches 0 run tellraw @a {"text":"[Serie] Eventos automaticos REANUDADOS.","color":"green"}
