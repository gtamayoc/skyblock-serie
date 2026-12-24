# Quest Trigger Router
execute if score @s sb_quest matches 1 run function skyblock:quests/menu
execute if score @s sb_quest matches 11..22 run function skyblock:quests/claim_dispatch
execute if score @s sb_quest matches 30 run function skyblock:quests/daily_claim
execute if score @s sb_quest matches 2..10 run function skyblock:quests/menu
execute if score @s sb_quest matches 23..29 run function skyblock:quests/menu
execute if score @s sb_quest matches 31.. run function skyblock:quests/menu
scoreboard players set @s sb_quest 0
