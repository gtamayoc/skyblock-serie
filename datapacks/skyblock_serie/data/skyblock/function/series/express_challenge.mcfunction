scoreboard players set #cid sb_challenge_id 1
scoreboard players set #ct sb_challenge_t 3600
scoreboard players operation #base_dmg sb_challenge_p = @s sb_dmg
bossbar set skyblock:event_bar name {"text":"Reto Express: 3 min sin dano!","color":"light_purple"}
bossbar set skyblock:event_bar color purple
bossbar set skyblock:event_bar max 3600
bossbar set skyblock:event_bar value 3600
bossbar set skyblock:event_bar visible true
tellraw @a {"text":"[RETO EXPRESS] Sobrevive 3 minutos sin recibir dano para ganar +200 SkyCoins!","color":"light_purple","bold":true}
