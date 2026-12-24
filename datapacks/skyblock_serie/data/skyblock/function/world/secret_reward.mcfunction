tag @s add sb_secret_found
scoreboard players add @s sb_coins 1000
scoreboard players add @s sb_level 3
advancement grant @s only skyblock:secret_island
title @s times 15 90 25
title @s title {"text":"SECRETO DESCUBIERTO","color":"light_purple","bold":true}
title @s subtitle {"text":"El Legado de giutaca123","color":"gold"}
playsound minecraft:ui.toast.challenge_complete master @s ~ ~ ~ 1 1
summon minecraft:firework_rocket 145 98 -135 {LifeTime:22,FireworksItem:{id:"minecraft:firework_rocket",count:1,components:{"minecraft:fireworks":{flight_duration:1,explosions:[{shape:"large_ball",has_twinkle:1b,colors:[I;16711935,16766720],fade_colors:[I;65535]}]}}}}
tellraw @s [{"text":"\n[SECRETO] ","color":"light_purple","bold":true},{"text":"Encontraste el Santuario Oculto de ","color":"white"},{"text":"giutaca123","color":"gold","bold":true},{"text":"! (+1000 SkyCoins, +3 Nivel de Isla y un cofre legendario).\n","color":"green"}]
give @s minecraft:written_book[minecraft:written_book_content={title:"Pergamino del Legado",author:"giutaca123",pages:[[{text:"EL LEGADO SECRETO\n\n",bold:true,color:"dark_purple"},{text:"Felicidades por llegar mas alla del horizonte, "},{text:"giutaca123",bold:true,color:"gold"},{text:" y comunidad.\n\nMuy pocos encuentran este santuario flotante. Que estas reliquias iluminen el resto de la serie!"}]]}] 1
