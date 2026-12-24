kill @e[tag=sb_epic_trader]
scoreboard players set #trader sb_trader_timer 6000
summon minecraft:wandering_trader ~1 ~ ~ {Tags:["sb_epic_trader"],Invulnerable:1b,PersistenceRequired:1b,CustomName:{text:"Mercader Epico",color:"aqua",bold:true},CustomNameVisible:1b,Offers:{Recipes:[{buy:{id:"minecraft:emerald",count:4},sell:{id:"minecraft:diamond",count:2},maxUses:8},{buy:{id:"minecraft:cobblestone",count:64},sell:{id:"minecraft:emerald",count:3},maxUses:12},{buy:{id:"minecraft:emerald",count:6},sell:{id:"minecraft:ender_pearl",count:4},maxUses:6},{buy:{id:"minecraft:emerald",count:10},sell:{id:"minecraft:golden_apple",count:2},maxUses:4},{buy:{id:"minecraft:emerald",count:8},sell:{id:"minecraft:blaze_rod",count:2},maxUses:6},{buy:{id:"minecraft:emerald",count:16},sell:{id:"minecraft:netherite_upgrade_smithing_template",count:1},maxUses:2}]}}
bossbar set skyblock:event_bar name {"text":"Mercader Epico activo","color":"aqua"}
bossbar set skyblock:event_bar color blue
bossbar set skyblock:event_bar max 6000
bossbar set skyblock:event_bar value 6000
bossbar set skyblock:event_bar visible true
tellraw @a {"text":"[EVENTO] El Mercader Epico estara 5 minutos cerca de ti!","color":"aqua","bold":true}
playsound minecraft:entity.wandering_trader.yes master @a ~ ~ ~ 1 1
