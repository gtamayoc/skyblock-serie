scoreboard players set #sec_tick sb_state 0
function skyblock:util/update_day
execute if score #day sb_day > #last_day sb_last_day run function skyblock:quests/daily_rotate
bossbar set skyblock:event_bar players @a
execute if entity @a[nbt={Dimension:"minecraft:the_nether"}] in minecraft:the_nether unless block 0 60 0 minecraft:bedrock run function skyblock:world/build_nether_islands
execute as @a at @s run function skyblock:quests/check_progress
execute as @a at @s run function skyblock:world/secret_check
function skyblock:ui/sidebar_update
