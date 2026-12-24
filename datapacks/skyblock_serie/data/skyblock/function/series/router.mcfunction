execute if score @s sb_event matches 1 run function skyblock:series/panel_menu
execute if score @s sb_event matches 11 run function skyblock:events/start_supply_drop
execute if score @s sb_event matches 12 run function skyblock:events/start_epic_trader
execute if score @s sb_event matches 13 run function skyblock:events/start_mini_raid
execute if score @s sb_event matches 14 run function skyblock:events/start_gold_rush
execute if score @s sb_event matches 15 run function skyblock:events/start_roulette
execute if score @s sb_event matches 16 run function skyblock:series/sub_gift
execute if score @s sb_event matches 17 run function skyblock:series/express_challenge
execute if score @s sb_event matches 18 run function skyblock:series/safe_troll
execute if score @s sb_event matches 19 run function skyblock:series/poll_start
execute if score @s sb_event matches 20 run function skyblock:series/toggle_pause
execute if score @s sb_event matches 21 run function skyblock:series/poll_vote_a
execute if score @s sb_event matches 22 run function skyblock:series/poll_vote_b
execute if score @s sb_event matches 2..10 run function skyblock:series/panel_menu
execute if score @s sb_event matches 23.. run function skyblock:series/panel_menu
scoreboard players set @s sb_event 0
