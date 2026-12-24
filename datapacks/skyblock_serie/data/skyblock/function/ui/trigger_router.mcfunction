execute as @a run scoreboard players enable @s sb_menu
execute as @a run scoreboard players enable @s sb_shop
execute as @a run scoreboard players enable @s sb_quest
execute as @a run scoreboard players enable @s sb_event
execute as @a run scoreboard players enable @s sb_home
execute as @a run scoreboard players enable @s sb_hud
execute as @a run scoreboard players enable @s sb_book
execute as @a[scores={sb_menu=1}] run function skyblock:ui/menu_main
execute as @a[scores={sb_menu=2}] run function skyblock:ui/menu_islands
execute as @a[scores={sb_menu=1..}] run scoreboard players set @s sb_menu 0
execute as @a[scores={sb_book=1..}] run function skyblock:ui/give_guide_book
execute as @a[scores={sb_book=1..}] run scoreboard players set @s sb_book 0
execute as @a[scores={sb_hud=1..}] run function skyblock:ui/toggle_hud
execute as @a[scores={sb_hud=1..}] run scoreboard players set @s sb_hud 0
execute as @a[scores={sb_home=1..}] at @s run function skyblock:ui/cmd_home
execute as @a[scores={sb_home=1..}] run scoreboard players set @s sb_home 0
execute as @a[scores={sb_shop=1..}] run function skyblock:economy/router
execute as @a[scores={sb_quest=1..}] run function skyblock:quests/router
execute as @a[scores={sb_event=1..}] at @s run function skyblock:series/router
