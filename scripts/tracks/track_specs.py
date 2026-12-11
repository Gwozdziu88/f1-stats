# Hand-written parts of the track pages. Race history comes from Jolpica (gen_track.py).
SPECS = {
'monza': dict(
    id='monza', file='TrackMonza', name='Autodromo Nazionale Monza', short='Monza', country='Italy', color='#DC2B31',
    sub='Monza, Italy · “The Temple of Speed”', tz='Europe/Rome', bbox='9.2700,45.6040,9.2990,45.6330',
    site='https://www.monzanet.it/en/',
    map=('/_blob/9aca289b852bf67e76017d796aa97d86', 'Monza track map with the 11 corners numbered and named, from the start straight through the Variante del Rettifilo, Curva Grande, Lesmo, Ascari to the Parabolica',
         'Map <a href="https://commons.wikimedia.org/wiki/File:Monza_track_map.svg">Will Pittenger</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>, via Wikimedia Commons. The old banked oval is shown in grey.'),
    facts=[('Opened', '3 September 1922'), ('Length', '5.793 km'), ('Turns', '11 (7 right, 4 left)'),
           ('Race laps', '53'), ('Race distance', '306.720 km'), ('Direction', 'Clockwise'),
           ('First F1 Grand Prix', '1950'), ('Lap record', '1:20.901, Lando Norris (2025)')],
    profile=('Monza was built in just 110 days in 1922 inside the royal park north of Milan, the third purpose-built racing circuit in the world after '
             'Brooklands and Indianapolis. It has held the Italian Grand Prix every year of the World Championship except 1980. Long straights and only '
             'eleven corners make it the fastest track on the calendar, so teams bring their lowest-downforce wings. The old banked oval still stands in the '
             'woods inside the circuit, and at Ferrari’s home race the tifosi flood the main straight after the finish to stand under the podium.'),
    wiki='https://en.wikipedia.org/wiki/Monza_Circuit',
    # Windy webcams near the circuit: (windy id, name, lat, lon); positions from windy.com, rounded to ~100 m
    webcams=[('1399535269', 'Seregno, looking north', 45.654, 9.194), ('1793901716', 'Osnago, looking north-west', 45.675, 9.389),
             ('1720128487', 'Ornago', 45.598, 9.422), ('1469302221', 'Bresso Airport', 45.537, 9.200)],
    webcam_note='There is no public webcam at the circuit itself, so these are the four nearest. Click a camera on the map, or a button below it, to watch today’s timelapse. Webcams provided by <a href="https://www.windy.com/">windy.com</a> (<a href="https://www.windy.com/webcams/add">add a webcam</a>).',
    records=[('1:20.901', 'Race lap record', 'Lando Norris, McLaren, 2025'),
             ('1:18.887', 'Fastest qualifying lap', 'Lewis Hamilton, Mercedes, 2020: 264.362 km/h, the fastest lap in F1 history'),
             ('372.2 km/h', 'Top speed', 'Juan Pablo Montoya, McLaren-Mercedes, 2005 (circuit record)'),
             ('0.010 s', 'Closest finish', 'Peter Gethin beat Ronnie Peterson in 1971; the top five were covered by 0.61 s')],
    history=[('1922', 'Built in 110 days', 'Opened on 3 September with a race won by a Fiat 501'),
             ('1950', 'In the first World Championship', 'Giuseppe Farina won and became the first champion'),
             ('1955', 'Banked oval added', 'Part of the Italian GP in some years up to 1961; it still stands today'),
             ('1971', 'The closest finish', 'Five cars within 0.61 s; Gethin won by a hundredth'),
             ('1980', 'The only year without Monza', 'The Italian GP moved to Imola while Monza was rebuilt'),
             ('2000', 'Today’s layout', 'Reshaped first chicane; 5.793 km since then'),
             ('2020', 'Two famous fast laps', 'Hamilton’s record pole lap, and Pierre Gasly’s surprise first win'),
             ('2026', 'An Italian wins at home', 'Kimi Antonelli, the first Italian winner at Monza since 1966')],
    numbers_note='Drivers and teams tied at the top are all named.',
    footer='Data: Jolpica F1, Monza circuit (monzanet.it), FIA, Formula1.com.', height=2600),

'spa': dict(
    id='spa', file='TrackSpa', name='Circuit de Spa-Francorchamps', short='Spa', country='Belgium', color='#C8102E',
    sub='Stavelot, Belgium · deep in the Ardennes forest', tz='Europe/Brussels', bbox='5.9550,50.4250,5.9850,50.4480',
    site='https://www.spa-francorchamps.be/en/',
    map=('/_blob/aaf7fb6302a93f056b472d03c87b0ac3', 'Spa-Francorchamps track map with the corners named, from La Source down through Eau Rouge and Raidillon, along the Kemmel straight to Les Combes, Pouhon, Stavelot, Blanchimont and the Bus Stop chicane',
         'Map <a href="https://commons.wikimedia.org/wiki/File:Spa-Francorchamps_of_Belgium.svg">Will Pittenger</a>, <a href="https://creativecommons.org/licenses/by-sa/3.0/">CC BY-SA 3.0</a>, via Wikimedia Commons.'),
    facts=[('Built', '1921'), ('Length', '7.004 km, the longest on the calendar'), ('Turns', '19'),
           ('Race laps', '44'), ('Race distance', '308.052 km'), ('Direction', 'Clockwise'),
           ('First F1 Grand Prix', '1950'), ('Lap record', '1:44.701, Sergio Pérez (2024)')],
    profile=('Spa was laid out in 1921 on public roads between the villages of Francorchamps, Malmedy and Stavelot, a triangle almost 15 km long. '
             'That old circuit was so fast and so dangerous that F1 left after 1970; it came back in 1983 to today’s layout, which keeps the best of the '
             'original, including the climb through Eau Rouge and Raidillon. At 7 km it is still the longest track of the season, and big enough for its own '
             'weather: it can rain at one end of the lap while the other end stays dry.'),
    wiki='https://en.wikipedia.org/wiki/Circuit_de_Spa-Francorchamps',
    webcams=[('yt:GJERAQsmd70', 'Official circuit stream', None, None), ('1793896777', 'Bérinzenne, near Spa', 50.460, 5.885), ('1577992890', 'Xhoffraix, near Malmedy', 50.459, 6.080),
             ('1581361459', 'High Fens, Waimes', 50.511, 6.073), ('1585820141', 'Laboru, Verviers', 50.553, 5.856)],
    webcam_note='The circuit streams live from the track on YouTube (the same stream as on <a href="https://www.spa-francorchamps.be/en/events/webcam/webcam">spa-francorchamps.be</a>); the four numbered cameras around it show the Ardennes weather. Click the flag or a camera on the map, or a button below it, to switch. Webcams provided by <a href="https://www.windy.com/">windy.com</a> (<a href="https://www.windy.com/webcams/add">add a webcam</a>).',
    records=[('1:44.701', 'Race lap record', 'Sergio Pérez, Red Bull, 2024'),
             ('6', 'Most wins', 'Michael Schumacher, who also made his F1 debut here in 1991'),
             ('6', 'Most poles', 'Lewis Hamilton'),
             ('1 lap', 'Shortest race', '2021: rain kept the cars behind the safety car, and half points were given')],
    history=[('1921', 'A road circuit is born', 'Almost 15 km of public roads through the Ardennes'),
             ('1950', 'In the first World Championship', 'Juan Manuel Fangio won for Alfa Romeo'),
             ('1970', 'Farewell to the old circuit', 'Pedro Rodríguez won the last race on the 14 km layout'),
             ('1983', 'F1 comes back', 'On today’s shorter layout; Alain Prost won for Renault'),
             ('1991', 'A star arrives', 'Michael Schumacher’s F1 debut for Jordan; a year later his first win'),
             ('1998', 'Chaos in the rain', 'A huge first-lap crash; only 8 cars finished and Damon Hill gave Jordan its first win'),
             ('2000', 'The pass of the century', 'Mika Häkkinen passed Michael Schumacher around a backmarker and won'),
             ('2021', 'The race that wasn’t', 'One lap behind the safety car; Max Verstappen was classified first'),
             ('2026', 'Mercedes wins again', 'Kimi Antonelli won on his way to the title')],
    moment=dict(year='2000', title='Häkkinen’s pass on Schumacher', yt='hyW1aT2utc0', by='FORMULA 1',
                text='Lap 41, flat out up the Kemmel straight towards Les Combes. Schumacher and Häkkinen came up behind the BAR of Ricardo Zonta; '
                     'Schumacher went left, Häkkinen dived right, and he came out in front to take the lead and the win. Still one of the greatest overtakes F1 has ever seen.'),
    numbers_note='Drivers and teams tied at the top are all named.',
    footer='Data: Jolpica F1, Circuit de Spa-Francorchamps (spa-francorchamps.be), FIA, Formula1.com.', height=2800),
}
