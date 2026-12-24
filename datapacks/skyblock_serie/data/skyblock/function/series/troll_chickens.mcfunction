summon minecraft:chicken ~ ~4 ~1
summon minecraft:chicken ~1 ~4 ~
summon minecraft:chicken ~-1 ~4 ~
summon minecraft:chicken ~ ~4 ~-1
tellraw @a {"text":"[TROLL] Lluvia de pollos de la audiencia!","color":"yellow","bold":true}
playsound minecraft:entity.chicken.ambient master @a ~ ~ ~ 1 1.2
