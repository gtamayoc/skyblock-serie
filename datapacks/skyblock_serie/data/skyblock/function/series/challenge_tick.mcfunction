scoreboard players remove #ct sb_challenge_t 1
execute store result bossbar skyblock:event_bar value run scoreboard players get #ct sb_challenge_t
execute if entity @p[scores={sb_dmg=1..}] if score @p sb_dmg > #base_dmg sb_challenge_p run function skyblock:series/challenge_fail
execute if score #cid sb_challenge_id matches 1 if score #ct sb_challenge_t matches ..0 run function skyblock:series/challenge_win
