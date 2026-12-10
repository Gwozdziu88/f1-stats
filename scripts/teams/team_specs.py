# Hand-written parts of the team pages. Numbers, the seasons table and the driver lists come from Jolpica (gen_team.py).
SPECS = {
'ferrari': dict(
    id='ferrari', file='TeamFerrari', name='Scuderia Ferrari', short='Ferrari', badge='SF', color='#DC2B31',
    sub='Maranello, Italy · in Formula 1 since 1950',
    facts=[('Full name', 'Scuderia Ferrari HP'), ('Base', 'Maranello, Italy'), ('Founded', '1929, by Enzo Ferrari'),
           ('Team principal', 'Fred Vasseur'), ('2026 drivers', 'Charles Leclerc, Lewis Hamilton'), ('2026 car', 'SF-26'),
           ('Power unit', 'Ferrari'), ('F1 debut', '1950 Monaco GP'), ('First win', '1951 British GP')],
    profile=('Enzo Ferrari started the Scuderia in 1929 to race Alfa Romeos, then built his own cars after the Second World War. '
             'Ferrari is the only team that has raced in every Formula 1 World Championship season since it began in 1950, '
             'and it is the most successful team in the sport’s history. Its golden eras came with Alberto Ascari in the early 1950s, Niki Lauda in the '
             'mid-1970s and Michael Schumacher, who won five drivers’ titles in a row from 2000 as Ferrari took six straight constructors’ crowns. '
             'The last title came in 2008; since then the team has won races but been runner-up at best.'),
    wiki='https://en.wikipedia.org/wiki/Scuderia_Ferrari',
    number_notes=['Grands Prix started, not counting the Indianapolis 500 (part of the drivers’ championship until 1960). Podiums count cars on the podium; '
                  'a car shared by two drivers in the 1950s counts once. Pole = started from the front of the grid.'],
    highlights=[('1950', 'First World Championship race', 'Monaco: Alberto Ascari finished 2nd'),
                ('1951', 'First win', 'British Grand Prix, José Froilán González'),
                ('1952', 'First drivers’ title', 'Ascari won it in 1952 and again in 1953'),
                ('1961', 'First constructors’ title', 'Phil Hill also won the drivers’ title in the “sharknose” 156'),
                ('1975', 'Lauda and the 312T', 'The start of three constructors’ titles in a row'),
                ('1979', 'Scheckter champion', 'The last drivers’ title for 21 years'),
                ('2000', 'Schumacher’s first Ferrari title', 'Five in a row, 2000–2004; constructors’ titles 1999–2004'),
                ('2007', 'Räikkönen by one point', 'Ferrari’s most recent drivers’ title; constructors’ again in 2008'),
                ('2026', 'Runner-up to Mercedes', 'Wins for Hamilton (Barcelona, his first for Ferrari) and Leclerc (Silverstone)')],
    logo=('/_blob/213e43c9db834cfb72f771e1fea62b84', 'Scuderia Ferrari logo', 'Logo: Wikimedia Commons (de.wikipedia), trademark of Ferrari S.p.A.'),
    # Car gallery: (year, car, who drove it / why it matters, image or None, photo credit)
    cars=[('1952', '500 F2', 'Ascari’s first title car', None, ''),
          ('1961', '156 “Sharknose”', 'Phil Hill champion; first constructors’ title', None, ''),
          ('1964', '158', 'John Surtees, champion on two and four wheels', None, ''),
          ('1975', '312T', 'Niki Lauda’s first title', '/_blob/0693b72c92a2e59ca1ef7d7a2b78730a', 'Photo <a href="https://www.flickr.com/people/23739231@N00">edvvc</a>, <a href="https://creativecommons.org/licenses/by/2.0">CC BY 2.0</a>, via <a href="https://commons.wikimedia.org/wiki/File:Ferrari_312T_1975.jpg">Wikimedia Commons</a>, cropped'),
          ('1979', '312T4', 'Jody Scheckter champion', None, ''),
          ('1990', '641', 'Alain Prost’s title fight with Senna', 'getty:getty_ferrari_1990.html', ''),
          ('2000', 'F1-2000', 'Schumacher’s first Ferrari title, ending a 21-year wait for a drivers’ crown', 'getty:getty_ferrari_2000.html', ''),
          ('2004', 'F2004', 'So fast in testing that Ferrari checked it for 12 hours; then won 15 of 18 races', 'getty:getty_ferrari_2004.html', ''),
          ('2007', 'F2007', 'Räikkönen champion by one point', 'getty:getty_ferrari_2007.html', ''),
          ('2024', 'SF-24', '5 wins, including Leclerc at Monaco and Monza', 'getty:getty_ferrari_2024.html', ''),
          ('2026', 'SF-26', 'Leclerc and Hamilton; runner-up', 'getty:getty_ferrari_2026.html', '')],
    # Car specs for "Compare": year -> rows of (label, value, score). score = number to rank on (higher is better), or None
    spec_rows=['Engine', 'Power', 'Max revs', 'Turbo', 'Hybrid', 'Weight', 'Gearbox', 'Fuel tank', 'Refuelling', 'Halo', 'Tyres', 'Downforce'],
    specs={
      '1975': ['3.0 L flat-12', ('495 hp', 495), ('12,200 rpm', 12200), 'No', 'No', '575 kg¹', '5-speed manual', '200 L',
               'No', 'No', 'Goodyear, 13″', 'Not published'],
      '1990': ['3.5 L V12', ('680 hp', 680), ('12,750 rpm', 12750), 'No (banned from 1989)', 'No', '503 kg¹', '7-speed semi-automatic', 'Not published',
               'No (banned 1984–1993)', 'No', 'Goodyear, 13″', 'Not published'],
      '2000': ['3.0 L V10', ('805 hp', 805), ('17,300 rpm', 17300), 'No', 'No', '600 kg²', '7-speed semi-automatic', 'Not published',
               'Yes (allowed 1994–2009)', 'No', 'Bridgestone, 13″ (grooved)', 'Not published'],
      '2004': ['3.0 L V10', ('865 hp', 865), ('18,300 rpm', 18300), 'No', 'No', '605 kg²', '7-speed semi-automatic', 'Not published',
               'Yes (allowed 1994–2009)', 'No', 'Bridgestone, 13″', 'Not published'],
      '2007': ['2.4 L V8', ('≈800 hp', 800), ('19,000 rpm (limit)', 19000), 'No', 'No', '600 kg²', '7-speed semi-automatic', 'Not published',
               'Yes (allowed 1994–2009)', 'No', 'Bridgestone, 13″', 'Not published'],
      '2024': ['1.6 L V6 turbo hybrid', ('≈1,000 hp⁴', 1000), ('15,000 rpm (limit)', 15000), 'Yes, single turbo', 'Yes, 120 kW electric motor + MGU-H',
               '798 kg²', '8-speed semi-automatic', 'Not published', 'No (banned since 2010)', 'Yes (since 2018)', 'Pirelli, 18″', 'Not published'],
      '2026': ['1.6 L V6 turbo hybrid', ('≈1,000 hp³', 1000), ('15,000 rpm (limit)', 15000), 'Yes, single turbo', 'Yes, 350 kW electric motor',
               '770 kg²', '8-speed semi-automatic', 'Not published', 'No (banned since 2010)', 'Yes (since 2018)', 'Pirelli, 18″', 'Not published'],
    },
    spec_notes=['¹ With water and oil, without the driver. ² With water, oil and the driver. Weights were measured differently, so they are not ranked.',
                '³ About 400 kW (≈536 hp) from the engine plus 350 kW (≈470 hp) from the electric motor.',
                '⁴ Ferrari does not publish total power; about 1,000 hp is the usual estimate (engine plus 120 kW electric).',
                'The highest power and revs among the selected cars are shown in team red. Teams rarely publish fuel tank size or downforce.',
                'Sources: Ferrari car pages and launch specs (312T, 641, F1-2000, F2004, F2007, SF-24, SF-26), Wikipedia, F1Technical.'],
    footer='Data: Jolpica F1, after the 2026 season.', height=4100),
}
