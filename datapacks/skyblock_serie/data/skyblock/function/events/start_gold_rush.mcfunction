scoreboard players set #gold sb_gold_rush 6000
bossbar set skyblock:event_bar name {"text":"Fiebre de Oro (+50% ventas)","color":"gold"}
bossbar set skyblock:event_bar color yellow
bossbar set skyblock:event_bar max 6000
bossbar set skyblock:event_bar value 6000
bossbar set skyblock:event_bar visible true
title @a title {"text":"FIEBRE DE ORO","color":"gold","bold":true}
title @a subtitle {"text":"+50% SkyCoins en tienda (5 min)","color":"yellow"}
tellraw @a {"text":"[EVENTO] Fiebre de Oro activa por 5 minutos! Vende tus recursos con +50% extra.","color":"gold","bold":true}
playsound minecraft:block.bell.use master @a ~ ~ ~ 1 1
