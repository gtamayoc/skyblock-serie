# Shop Trigger Router
execute if score @s sb_shop matches 1 run function skyblock:economy/shop_menu
execute if score @s sb_shop matches 2 run function skyblock:economy/shop_sell
execute if score @s sb_shop matches 3 run function skyblock:economy/shop_basic
execute if score @s sb_shop matches 4 run function skyblock:economy/shop_mobs
execute if score @s sb_shop matches 5 run function skyblock:economy/shop_special
execute if score @s sb_shop matches 11 run function skyblock:economy/sell_11
execute if score @s sb_shop matches 12 run function skyblock:economy/sell_12
execute if score @s sb_shop matches 13 run function skyblock:economy/sell_13
execute if score @s sb_shop matches 14 run function skyblock:economy/sell_14
execute if score @s sb_shop matches 15 run function skyblock:economy/sell_15
execute if score @s sb_shop matches 16 run function skyblock:economy/sell_16
execute if score @s sb_shop matches 21 run function skyblock:economy/buy_21
execute if score @s sb_shop matches 22 run function skyblock:economy/buy_22
execute if score @s sb_shop matches 23 run function skyblock:economy/buy_23
execute if score @s sb_shop matches 24 run function skyblock:economy/buy_24
execute if score @s sb_shop matches 25 run function skyblock:economy/buy_25
execute if score @s sb_shop matches 31 run function skyblock:economy/buy_31
execute if score @s sb_shop matches 32 run function skyblock:economy/buy_32
execute if score @s sb_shop matches 33 run function skyblock:economy/buy_33
execute if score @s sb_shop matches 34 run function skyblock:economy/buy_34
execute if score @s sb_shop matches 41 run function skyblock:economy/buy_41
execute if score @s sb_shop matches 42 run function skyblock:economy/buy_42
execute if score @s sb_shop matches 43 run function skyblock:economy/buy_43
execute if score @s sb_shop matches 44 run function skyblock:economy/buy_44
scoreboard players set @s sb_shop 0
