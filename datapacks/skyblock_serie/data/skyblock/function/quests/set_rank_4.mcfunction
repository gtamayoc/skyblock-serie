scoreboard players set @s sb_rank 4
team join sb_r4 @s
title @s title {"text":"RANGO ASCENDIDO","color":"gold","bold":true}
title @s subtitle {"text":"[Leyenda]","color":"white"}
tellraw @a [{"text":"[Rango] ","color":"gold","bold":true},{"selector":"@s"},{"text":" ahora es ","color":"white"},{"text":"[Leyenda]","color":"gold","bold":true}]
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 1 1.1
