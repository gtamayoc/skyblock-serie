scoreboard players set #cid sb_challenge_id 0
bossbar set skyblock:event_bar visible false
tellraw @a {"text":"[RETO EXPRESS] Fallaste al recibir dano! Intentalo de nuevo luego.","color":"red"}
playsound minecraft:entity.villager.no master @a ~ ~ ~ 0.9 0.9
