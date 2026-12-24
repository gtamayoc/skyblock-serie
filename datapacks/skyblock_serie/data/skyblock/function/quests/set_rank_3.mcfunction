scoreboard players set @s sb_rank 3
team join sb_r3 @s
title @s title {"text":"RANGO ASCENDIDO","color":"light_purple","bold":true}
title @s subtitle {"text":"[Conquistador]","color":"white"}
tellraw @a [{"text":"[Rango] ","color":"gold","bold":true},{"selector":"@s"},{"text":" ahora es ","color":"white"},{"text":"[Conquistador]","color":"light_purple","bold":true}]
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 1 1.1
