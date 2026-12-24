scoreboard players set @s sb_q5 1
advancement grant @s only skyblock:q5
tellraw @s [{"text":"[Mision Lista] ","color":"aqua","bold":true},{"text":"Explorador de la Jungla ","color":"yellow"},{"text":"[Reclamar]","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 15"}}]
playsound minecraft:entity.player.levelup master @s ~ ~ ~ 0.7 1.4
