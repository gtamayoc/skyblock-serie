scoreboard players set @s sb_rank 2
team join sb_r2 @s
title @s title {"text":"RANGO ASCENDIDO","color":"aqua","bold":true}
title @s subtitle {"text":"[Arquitecto]","color":"white"}
tellraw @a [{"text":"[Rango] ","color":"gold","bold":true},{"selector":"@s"},{"text":" ahora es ","color":"white"},{"text":"[Arquitecto]","color":"aqua","bold":true}]
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 1 1.1
