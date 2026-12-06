"""2026 settings for gen_race.py: data quirks we checked by hand, per round."""
# notes under the race result, e.g. for post-race penalties we applied ourselves (corrections2026.py)
FINAL = 23  # last round of the season: the standings are final
RESNOTE = {23: 'Includes Lando Norris’s five-second post-race penalty, which moved him from fourth to fifth behind George Russell. The lap-by-lap chart shows the order on track.'}
REDFLAG = {6, 12, 13, 19}
# per-round UTC offset where the country default is wrong (US daylight time ends in early November; Austin is Central time)
TZR = {18: -5, 21: -8}
# extra labels for individual stops: (round, driver, stop) -> label; these are also left out of the fastest time
TAGS = {(19, c, s): 'at the restart' for c, s in [('LAW', 4), ('SAI', 3), ('HIR', 4), ('PER', 4), ('ALB', 4)]}
# stops made behind the Safety Car whose pit lane times are far below any green-flag stop: listed, but kept out of the fastest time
SCSTOPS = {15: {36}}
# drive-through penalties: Jolpica lists them as pit stops (checked against race reports)
DRIVETHROUGH = {(4, 'BOT', 30), (12, 'LIN', 5), (12, 'COL', 8)}
GARAGE = {(22,'STR',24):'', (19,'LAW',45):'at the restart', (16,'PIA',2):'', (16,'BOR',2):'', (16,'HUL',2):'', (16,'STR',2):'', (1,'ALO',13):'garage, then rejoined', (1,'STR',34):'garage, then rejoined', (1,'STR',11):'', (1,'STR',26):''}
PITNOTE = {1: 'Aston Martin really did park both cars in the garage for checks and adjustments, then sent them back out: Alonso spent about 16 minutes inside before rejoining (he retired for good after 21 laps), and Stroll about 18 minutes before going back out to finish 15 laps down.',
           6: 'They include the time cars sat in the pit lane while the race was red-flagged, plus the restart procedure.',
           19: 'They include the time cars sat in the pit lane while the race was red-flagged after Valtteri Bottas’s crash. The stops marked “at the restart”, all at 15:44, came as the race restarted and are not comparable with normal stops either.',
           22: 'Lance Stroll’s stop of 1 min 19 s on lap 24 came a lap before he retired.',
           16: 'On lap 2 Piastri, Bortoleto, Stroll and Hülkenberg changed to intermediates while the race was being restarted after a lap behind the Safety Car, so their times are not comparable with normal stops.'}
START_OVERRIDE = {4: '17:00:00Z', 16: '08:33:00Z'}  # Miami 2026 started 3 hours early because of storms; Jolpica still has the planned time

NAMES = {1: 'Race2026_01_Australia', 2: 'Race2026_02_China', 3: 'Race2026_03_Japan', 4: 'Race2026_04_Miami', 5: 'Race2026_05_Canada', 6: 'Race2026_06_Monaco', 7: 'Race2026_07_Barcelona', 8: 'Race2026_08_Austria', 9: 'Race2026_09_Britain', 10: 'Race2026_10_Belgium', 11: 'Race2026_11_Hungary', 12: 'Race2026_12_Netherlands', 13: 'Race2026_13_Italy', 14: 'Race2026_14_Madrid', 15: 'Race2026_15_Azerbaijan', 16: 'Race2026_16_Malaysia', 17: 'Race2026_17_Singapore', 18: 'Race2026_18_USA', 19: 'Race2026_19_Mexico', 20: 'Race2026_20_Brazil', 21: 'Race2026_21_LasVegas', 22: 'Race2026_22_Qatar', 23: 'Race2026_23_AbuDhabi'}
