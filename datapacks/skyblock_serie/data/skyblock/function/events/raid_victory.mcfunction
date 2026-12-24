scoreboard players set #raid_alive sb_state 0
scoreboard players add @a sb_coins 250
tellraw @a {"text":"[EVENTO] Victoria contra el Capitan! +250 SkyCoins.","color":"green","bold":true}
playsound minecraft:ui.toast.challenge_complete master @a ~ ~ ~ 0.9 1.2
