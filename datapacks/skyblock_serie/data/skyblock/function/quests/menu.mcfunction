tellraw @s [{"text":"\n--- ","color":"dark_gray"},{"text":"MISIONES SKYBLOCK SERIE","color":"aqua","bold":true},{"text":" ---","color":"dark_gray"}]
execute if score @s sb_q1 matches 2 run tellraw @s {"text":"[✓] 1. Picapedrero (Completada)","color":"gray"}
execute if score @s sb_q1 matches 1 run tellraw @s {"text":"[★ RECLAMAR] 1. Picapedrero (+80)","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 11"}}
execute unless score @s sb_q1 matches 1..2 run tellraw @s {"text":"[ ] 1. Picapedrero - Mina 64 adoquines (+80)","color":"yellow"}
execute if score @s sb_q2 matches 2 run tellraw @s {"text":"[✓] 2. Lenador (Completada)","color":"gray"}
execute if score @s sb_q2 matches 1 run tellraw @s {"text":"[★ RECLAMAR] 2. Lenador (+80)","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 12"}}
execute unless score @s sb_q2 matches 1..2 run tellraw @s {"text":"[ ] 2. Lenador - Tala 16 troncos de roble (+80)","color":"yellow"}
execute if score @s sb_q3 matches 2 run tellraw @s {"text":"[✓] 3. Primera Fortuna (Completada)","color":"gray"}
execute if score @s sb_q3 matches 1 run tellraw @s {"text":"[★ RECLAMAR] 3. Primera Fortuna (+100)","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 13"}}
execute unless score @s sb_q3 matches 1..2 run tellraw @s {"text":"[ ] 3. Primera Fortuna - Reune 200 SkyCoins (+100)","color":"yellow"}
execute if score @s sb_q4 matches 2 run tellraw @s {"text":"[✓] 4. Explorador del Desierto (Completada)","color":"gray"}
execute if score @s sb_q4 matches 1 run tellraw @s {"text":"[★ RECLAMAR] 4. Explorador del Desierto (+150)","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 14"}}
execute unless score @s sb_q4 matches 1..2 run tellraw @s {"text":"[ ] 4. Explorador del Desierto - Visita la Isla del Desierto (+150)","color":"yellow"}
execute if score @s sb_q5 matches 2 run tellraw @s {"text":"[✓] 5. Explorador de la Jungla (Completada)","color":"gray"}
execute if score @s sb_q5 matches 1 run tellraw @s {"text":"[★ RECLAMAR] 5. Explorador de la Jungla (+150)","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 15"}}
execute unless score @s sb_q5 matches 1..2 run tellraw @s {"text":"[ ] 5. Explorador de la Jungla - Visita la Isla de la Jungla (+150)","color":"yellow"}
execute if score @s sb_q6 matches 2 run tellraw @s {"text":"[✓] 6. Minero de Setas (Completada)","color":"gray"}
execute if score @s sb_q6 matches 1 run tellraw @s {"text":"[★ RECLAMAR] 6. Minero de Setas (+200)","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 16"}}
execute unless score @s sb_q6 matches 1..2 run tellraw @s {"text":"[ ] 6. Minero de Setas - Visita la Isla de Setas (+200)","color":"yellow"}
execute if score @s sb_q7 matches 2 run tellraw @s {"text":"[✓] 7. Viajero del Nether (Completada)","color":"gray"}
execute if score @s sb_q7 matches 1 run tellraw @s {"text":"[★ RECLAMAR] 7. Viajero del Nether (+250)","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 17"}}
execute unless score @s sb_q7 matches 1..2 run tellraw @s {"text":"[ ] 7. Viajero del Nether - Entra al Nether Skyblock (+250)","color":"yellow"}
execute if score @s sb_q8 matches 2 run tellraw @s {"text":"[✓] 8. Cazador de Blazes (Completada)","color":"gray"}
execute if score @s sb_q8 matches 1 run tellraw @s {"text":"[★ RECLAMAR] 8. Cazador de Blazes (+300)","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 18"}}
execute unless score @s sb_q8 matches 1..2 run tellraw @s {"text":"[ ] 8. Cazador de Blazes - Derrota 3 Blazes (+300)","color":"yellow"}
execute if score @s sb_q9 matches 2 run tellraw @s {"text":"[✓] 9. Alquimista Infernal (Completada)","color":"gray"}
execute if score @s sb_q9 matches 1 run tellraw @s {"text":"[★ RECLAMAR] 9. Alquimista Infernal (+200)","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 19"}}
execute unless score @s sb_q9 matches 1..2 run tellraw @s {"text":"[ ] 9. Alquimista Infernal - Consigue verruga del Nether (+200)","color":"yellow"}
execute if score @s sb_q10 matches 2 run tellraw @s {"text":"[✓] 10. Santuario del End (Completada)","color":"gray"}
execute if score @s sb_q10 matches 1 run tellraw @s {"text":"[★ RECLAMAR] 10. Santuario del End (+300)","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 20"}}
execute unless score @s sb_q10 matches 1..2 run tellraw @s {"text":"[ ] 10. Santuario del End - Visita el Santuario del Portal del End (+300)","color":"yellow"}
execute if score @s sb_q11 matches 2 run tellraw @s {"text":"[✓] 11. Mata Dragones (Completada)","color":"gray"}
execute if score @s sb_q11 matches 1 run tellraw @s {"text":"[★ RECLAMAR] 11. Mata Dragones (+1000)","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 21"}}
execute unless score @s sb_q11 matches 1..2 run tellraw @s {"text":"[ ] 11. Mata Dragones - Derrota al Ender Dragon (+1000)","color":"yellow"}
execute if score @s sb_q12 matches 2 run tellraw @s {"text":"[✓] 12. Magnate del Cielo (Completada)","color":"gray"}
execute if score @s sb_q12 matches 1 run tellraw @s {"text":"[★ RECLAMAR] 12. Magnate del Cielo (+500)","color":"green","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 22"}}
execute unless score @s sb_q12 matches 1..2 run tellraw @s {"text":"[ ] 12. Magnate del Cielo - Reune 2000 SkyCoins (+500)","color":"yellow"}
tellraw @s [{"text":"\n[Reto Diario - Reclamar]","color":"gold","bold":true,"click_event":{"action":"run_command","command":"/trigger sb_quest set 30"},"hover_event":{"action":"show_text","value":{"text":"Recompensa: +120 SkyCoins","color":"yellow"}}}]
