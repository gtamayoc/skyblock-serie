scoreboard players set @s sb_q12 1
advancement grant @s only skyblock:q12
tellraw @s [{"text":"[Mision Lista] ","color":"aqua","bold":true},{"text":"Magnate del Cielo ","color":"yellow"},{"text":"[Reclamar]","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 22"}}]
playsound minecraft:entity.player.levelup master @s ~ ~ ~ 0.7 1.4
