execute unless block ~2 ~-1 ~ minecraft:air run setblock ~2 ~ ~ minecraft:chest{LootTable:"skyblock:chests/subscriber_gift"}
execute if block ~2 ~-1 ~ minecraft:air in minecraft:overworld run setblock 3 65 0 minecraft:chest{LootTable:"skyblock:chests/subscriber_gift"}
title @a title {"text":"¡Regalo de la Comunidad!","color":"green","bold":true}
title @a subtitle {"text":"Gracias por apoyar a giutaca123","color":"gold"}
tellraw @a {"text":"[COMUNIDAD] Se entrego un Regalo de Suscriptor! Revisa tu isla (o X=3 Y=65 Z=0).","color":"green","bold":true}
playsound minecraft:ui.toast.challenge_complete master @a ~ ~ ~ 0.9 1.3
