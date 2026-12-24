scoreboard players set #cid sb_challenge_id 0
bossbar set skyblock:event_bar visible false
scoreboard players add @a sb_coins 200
tellraw @a {"text":"[RETO EXPRESS] SUPERADO! +200 SkyCoins.","color":"green","bold":true}
playsound minecraft:ui.toast.challenge_complete master @a ~ ~ ~ 1 1.2
