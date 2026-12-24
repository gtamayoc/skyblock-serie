execute if score @s sb_home_cd matches 1.. run tellraw @s {"text":"[Home] Espera a que termine el cooldown de 30s.","color":"red"}
execute if score @s sb_home_cd matches 1.. run return 0
execute if entity @s[y=-64,dy=63] run tellraw @s {"text":"[Home] No puedes usar /home cayendo al vacio!","color":"red"}
execute if entity @s[y=-64,dy=63] run return 0
execute if block ~ ~-1 ~ minecraft:air run tellraw @s {"text":"[Home] Debes estar sobre suelo firme para usar /home.","color":"red"}
execute if block ~ ~-1 ~ minecraft:air run return 0
execute in minecraft:overworld run teleport @s 0.5 65.5 0.5 0 0
scoreboard players set @s sb_home_cd 600
playsound minecraft:entity.enderman.teleport master @s ~ ~ ~ 0.8 1.2
tellraw @s {"text":"[Home] Regresaste a tu isla inicial.","color":"green"}
