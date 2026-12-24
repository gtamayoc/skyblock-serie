scoreboard players set @s sb_q9 1
advancement grant @s only skyblock:q9
tellraw @s [{"text":"[Mision Lista] ","color":"aqua","bold":true},{"text":"Alquimista Infernal ","color":"yellow"},{"text":"[Reclamar]","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 19"}}]
playsound minecraft:entity.player.levelup master @s ~ ~ ~ 0.7 1.4
