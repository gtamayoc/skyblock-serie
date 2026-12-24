title @a title {"text":"MINI-INVASION","color":"red","bold":true}
title @a subtitle {"text":"Derrota al Capitan (+250 SkyCoins)","color":"yellow"}
tellraw @a {"text":"[EVENTO] Una mini-invasion se acerca! Derrota al Capitan para ganar +250 SkyCoins.","color":"red","bold":true}
playsound minecraft:event.raid.horn master @a ~ ~ ~ 0.9 1
summon minecraft:zombie ~4 ~1 ~ {Tags:["sb_raid_mob"]}
summon minecraft:skeleton ~-4 ~1 ~ {Tags:["sb_raid_mob"]}
summon minecraft:zombie ~ ~1 ~4 {Tags:["sb_raid_boss","sb_raid_mob"],CustomName:{text:"Capitan de Invasion",color:"red",bold:true},CustomNameVisible:1b,Health:40.0f,attributes:[{id:"minecraft:max_health",base:40.0d}]}
scoreboard players set #raid_alive sb_state 1
