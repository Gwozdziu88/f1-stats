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
}
