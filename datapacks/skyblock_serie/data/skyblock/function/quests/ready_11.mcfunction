scoreboard players set @s sb_q11 1
advancement grant @s only skyblock:q11
tellraw @s [{"text":"[Mision Lista] ","color":"aqua","bold":true},{"text":"Mata Dragones ","color":"yellow"},{"text":"[Reclamar]","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 21"}}]
playsound minecraft:entity.player.levelup master @s ~ ~ ~ 0.7 1.4
