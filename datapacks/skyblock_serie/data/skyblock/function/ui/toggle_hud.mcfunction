execute if score @s sb_hud_off matches 1 run scoreboard players set @s sb_tmp 0
execute unless score @s sb_hud_off matches 1 run scoreboard players set @s sb_tmp 1
scoreboard players operation @s sb_hud_off = @s sb_tmp
execute if score @s sb_hud_off matches 1 run tellraw @s {"text":"[HUD] Panel lateral ocultado.","color":"gray"}
execute if score @s sb_hud_off matches 0 run tellraw @s {"text":"[HUD] Panel lateral activado.","color":"green"}
function skyblock:ui/sidebar_update
