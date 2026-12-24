scoreboard players set @s sb_q6 1
advancement grant @s only skyblock:q6
tellraw @s [{"text":"[Mision Lista] ","color":"aqua","bold":true},{"text":"Minero de Setas ","color":"yellow"},{"text":"[Reclamar]","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 16"}}]
playsound minecraft:entity.player.levelup master @s ~ ~ ~ 0.7 1.4
