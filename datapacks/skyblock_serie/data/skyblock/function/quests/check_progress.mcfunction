# Automatic quest condition checks (every 20 ticks)
execute unless score @s sb_q1 matches 1..2 if score @s sb_cobble matches 64.. run function skyblock:quests/ready_1
execute unless score @s sb_q2 matches 1..2 if score @s sb_logs matches 16.. run function skyblock:quests/ready_2
execute unless score @s sb_q3 matches 1..2 if score @s sb_coins matches 200.. run function skyblock:quests/ready_3
execute unless score @s sb_q4 matches 1..2 if entity @s[x=60,y=64,z=0,distance=..14] run function skyblock:quests/ready_4
execute unless score @s sb_q5 matches 1..2 if entity @s[x=-60,y=68,z=25,distance=..14] run function skyblock:quests/ready_5
execute unless score @s sb_q6 matches 1..2 if entity @s[x=55,y=60,z=55,distance=..14] run function skyblock:quests/ready_6
execute unless score @s sb_q7 matches 1..2 if entity @s[nbt={Dimension:"minecraft:the_nether"}] run function skyblock:quests/ready_7
execute unless score @s sb_q8 matches 1..2 if score @s sb_blaze_k matches 3.. run function skyblock:quests/ready_8
execute store result score @s sb_tmp run clear @s minecraft:nether_wart 0
execute unless score @s sb_q9 matches 1..2 if score @s sb_tmp matches 1.. run function skyblock:quests/ready_9
execute unless score @s sb_q10 matches 1..2 if entity @s[x=0,y=76,z=105,distance=..14] run function skyblock:quests/ready_10
execute unless score @s sb_q11 matches 1..2 if score @s sb_dragon_k matches 1.. run function skyblock:quests/ready_11
execute unless score @s sb_q12 matches 1..2 if score @s sb_coins matches 2000.. run function skyblock:quests/ready_12
execute if score #daily sb_daily_id matches 1 run scoreboard players operation @s sb_daily_prog = @s sb_cobble
execute if score #daily sb_daily_id matches 1 run scoreboard players operation @s sb_daily_prog -= @s sb_daily_base
execute if score #daily sb_daily_id matches 2 run scoreboard players operation @s sb_daily_prog = @s sb_kills
execute if score #daily sb_daily_id matches 2 run scoreboard players operation @s sb_daily_prog -= @s sb_daily_base
execute if score #daily sb_daily_id matches 3 run scoreboard players operation @s sb_daily_prog = @s sb_logs
execute if score #daily sb_daily_id matches 3 run scoreboard players operation @s sb_daily_prog -= @s sb_daily_base
