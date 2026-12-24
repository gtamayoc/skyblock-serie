execute if score @s sb_quests_done matches 3..5 if score @s sb_rank matches ..0 run function skyblock:quests/set_rank_1
execute if score @s sb_quests_done matches 6..8 if score @s sb_rank matches ..1 run function skyblock:quests/set_rank_2
execute if score @s sb_quests_done matches 9..11 if score @s sb_rank matches ..2 run function skyblock:quests/set_rank_3
execute if score @s sb_quests_done matches 12.. if score @s sb_rank matches ..3 run function skyblock:quests/set_rank_4
