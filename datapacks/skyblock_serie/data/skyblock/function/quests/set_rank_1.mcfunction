scoreboard players set @s sb_rank 1
team join sb_r1 @s
title @s title {"text":"RANGO ASCENDIDO","color":"green","bold":true}
title @s subtitle {"text":"[Colono]","color":"white"}
tellraw @a [{"text":"[Rango] ","color":"gold","bold":true},{"selector":"@s"},{"text":" ahora es ","color":"white"},{"text":"[Colono]","color":"green","bold":true}]
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 1 1.1
