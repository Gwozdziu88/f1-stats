# Hand-written parts of the driver pages. Numbers and the seasons table come from Jolpica (stats.py).
CC = lambda who, page, lic, licurl, what: f'{what} · Photo <a href="{page}">{who}</a>, <a href="{licurl}">{lic}</a>, cropped'
BYSA4 = 'https://creativecommons.org/licenses/by-sa/4.0/'
BYSA3 = 'https://creativecommons.org/licenses/by-sa/3.0/'
OPEN_NOTE = '* 2026 after round 22 of 23.'
SPECS = {
'hamilton': dict(
    id='hamilton', file='DriverHamilton', code='HAM', color='#DC2B31',
    sub='<span style="font-weight: 700; color: #DC2B31">#44</span> · Ferrari',
    facts=[('Team', 'Ferrari'), ('Car number', '44'), ('Code', 'HAM'), ('Nationality', 'British'), ('Born', '7 January 1985 (age 41)'),
           ('Birthplace', 'Stevenage, England'), ('F1 debut', '2007 Australian GP'), ('Teams', 'McLaren, Mercedes, Ferrari')],
    profile=('Lewis Hamilton was racing karts at eight and signed by McLaren’s young driver programme at 13. He reached Formula 1 with McLaren in 2007, '
             'finished on the podium in his first race and missed the title by a single point as a rookie. A year later he became champion on the last corner '
             'of the last lap in Brazil. After moving to Mercedes in 2013 he won six more titles, equalling Michael Schumacher’s record of seven, and he holds the '
             'records for most wins and most pole positions. He joined Ferrari in 2025 and won his first Grand Prix for the team in 2026.'),
    wiki='https://en.wikipedia.org/wiki/Lewis_Hamilton',
    number_notes=['Grands Prix started, from Jolpica F1. Pole positions count the driver who started from P1, as the official statistics do.'],
    helmet=('hamilton-helmet-2013.webp', 'Lewis Hamilton’s 2013 Mercedes helmet: yellow with green, red and blue stripes and Petronas branding',
            CC('Morio', 'https://commons.wikimedia.org/wiki/File:Lewis_Hamilton_2013_helmet_2017_Museo_Fernando_Alonso.jpg', 'CC BY-SA 4.0', BYSA4, '2013 design')),
    junior=[('1995', 'British cadet karting champion', 'At ten; that winter he told Ron Dennis he wanted to race for McLaren'),
            ('1998', 'Signed by McLaren', 'Joined the team’s young driver programme at 13'),
            ('2000', 'European Formula A karting champion', None),
            ('2003', 'British Formula Renault champion', None),
            ('2005', 'Formula 3 Euro Series champion', '15 wins from 20 races'),
            ('2006', 'GP2 champion', 'As a rookie, then straight into F1')],
    highlights=[('2007', 'Podium on debut, first win in Canada', 'Lost the title by one point as a rookie'),
                ('2008', 'First world title', 'Passed Timo Glock in the last corners in Brazil'),
                ('2013', 'Joined Mercedes', 'First Mercedes win in Hungary'),
                ('2014', 'Titles two and three', '2014 and 2015, 21 wins across the two seasons'),
                ('2017', 'Four titles in a row', '2017 to 2020'),
                ('2020', 'Seventh title, record 92nd win', 'Equalled Schumacher’s titles and passed his win total'),
                ('2021', '100th win; title lost on the last lap', 'Abu Dhabi decider against Max Verstappen'),
                ('2024', 'Record ninth British GP win', 'Then left Mercedes after 12 seasons'),
                ('2025', 'Joined Ferrari', 'Won the Sprint in China'),
                ('2026', 'First Grand Prix win for Ferrari', 'Barcelona; 5th in the championship, one point behind Norris')],
    footer='Data: Jolpica F1, after the 2026 season. Helmet photo: Wikimedia Commons.', height=1900),
'norris': dict(
    id='norris', file='DriverNorris', code='NOR', color='#FF8A1F', ink='#1d1d1f',
    sub='<span style="font-weight: 700; color: #FF8A1F">#1</span> · McLaren',
    facts=[('Team', 'McLaren'), ('Car number', '1 (4 until 2025)'), ('Code', 'NOR'), ('Nationality', 'British'), ('Born', '13 November 1999 (age 27)'),
           ('Birthplace', 'Bristol, England'), ('F1 debut', '2019 Australian GP')],
    profile=('Lando Norris became the youngest world karting champion at 14 and won four junior single-seater titles in two years. McLaren signed him as a '
             'test driver and gave him a race seat in 2019, and he has driven only for McLaren in Formula 1. His first win came in Miami in 2024, the year he '
             'finished runner-up. In 2025 he won seven races and beat Max Verstappen and teammate Oscar Piastri to the title at the Abu Dhabi finale, '
             'and in 2026 he raced with number 1, finishing 4th.'),
    wiki='https://en.wikipedia.org/wiki/Lando_Norris',
    number_notes=['Grands Prix started, from Jolpica F1. Points include Sprint points.'],
    signature=('norris-signature.png', 64),
    helmet=('norris-helmet-2024.webp', 'Lando Norris’s 2024 McLaren helmet: neon yellow with black swirling lines',
            CC('Liauzh', 'https://commons.wikimedia.org/wiki/File:Lando_Norris_Helmet_2024.jpg', 'CC BY-SA 4.0', BYSA4, '2024 design')),
    junior=[('2014', 'World karting champion', 'CIK-FIA KF title, the youngest ever at 14'),
            ('2015', 'British F4 champion', 'MSA Formula, in his first car season'),
            ('2016', 'Three titles in one year', 'Toyota Racing Series, Formula Renault Eurocup and Formula Renault NEC'),
            ('2017', 'European Formula 3 champion', 'As a rookie; also joined McLaren as test driver'),
            ('2018', 'Formula 2 runner-up', 'Behind George Russell')],
    highlights=[('2019', 'F1 debut with McLaren', None),
                ('2020', 'First podium', 'Third in Austria, fastest lap on the last lap'),
                ('2021', 'First pole position', 'Russia, where late rain took the win away'),
                ('2024', 'First Grand Prix win', 'Miami; runner-up in the championship'),
                ('2025', 'World champion', 'Seven wins; settled at the Abu Dhabi finale'),
                ('2026', 'Racing with number 1', 'Wins in Hungary, the Netherlands and São Paulo; 4th in the championship')],
    footer='Data: Jolpica F1, after the 2026 season. Signature: Wikimedia Commons (CC0). Helmet photo: Wikimedia Commons.', height=1700),
'schumacher': dict(
    id='michael_schumacher', file='DriverSchumacher', code='MSC', color='#DC2B31',
    sub='Retired · Ferrari, Benetton, Mercedes, Jordan',
    facts=[('Nationality', 'German'), ('Born', '3 January 1969 (age 57)'), ('Birthplace', 'Hürth, West Germany'), ('F1 debut', '1991 Belgian GP'),
           ('Last race', '2012 Brazilian GP'), ('Teams', 'Jordan, Benetton, Ferrari, Mercedes')],
    profile=('Michael Schumacher grew up at his father’s karting track in Kerpen and won the German and European karting titles in 1987. He made his '
             'Formula 1 debut for Jordan at Spa in 1991, joined Benetton after one race and won two titles with them in 1994 and 1995. In 1996 he moved to '
             'Ferrari, and from 2000 to 2004 he won five titles in a row, Ferrari’s first drivers’ titles since 1979. His seven titles and 91 wins were '
             'records for years. He retired in 2006 and came back for three seasons with Mercedes from 2010 to 2012.'),
    wiki='https://en.wikipedia.org/wiki/Michael_Schumacher',
    number_notes=['Grands Prix started, from Jolpica F1. Points as scored at the time, under the points systems of each season.'],
    table_notes=['† Excluded from the 1997 championship after colliding with Jacques Villeneuve at the final race in Jerez; his results and wins stayed in the records.'],
    signature=('schumacher-signature.png', 56),
    helmet=('schumacher-helmet-2001.webp', 'Michael Schumacher’s 2001 Ferrari helmet: red with white stars on top and sponsor logos',
            CC('Morio', 'https://commons.wikimedia.org/wiki/File:Michael_Schumacher_2001_helmet_front-right_2019_Michael_Schumacher_Private_Collection.jpg', 'CC BY-SA 4.0', BYSA4, '2001 design, his fourth title year')),
    junior=[('1984', 'German junior karting champion', 'Learned at the family’s karting track in Kerpen'),
            ('1987', 'German and European karting champion', None),
            ('1988', 'Formula König champion', 'His first season in cars'),
            ('1990', 'German Formula 3 champion', 'Also won the Macau Grand Prix'),
            ('1990', 'Mercedes junior team', 'Won sportscar races for Sauber-Mercedes in 1990 and 1991')],
    highlights=[('1991', 'Debut with Jordan at Spa', 'Qualified seventh; Benetton signed him for the next race'),
                ('1992', 'First win', 'Belgian Grand Prix, a year after his debut'),
                ('1994', 'First world title', 'Settled by a collision with Damon Hill in Adelaide'),
                ('1995', 'Second title with Benetton', 'Nine wins'),
                ('1996', 'Joined Ferrari', 'Three wins in his first season'),
                ('1999', 'Broken leg at Silverstone', 'Missed six races'),
                ('2000', 'Ferrari champion', 'First of five titles in a row, to 2004'),
                ('2002', 'On the podium in every race', '11 wins from 17 races'),
                ('2004', '13 wins in one season', 'His seventh and last title'),
                ('2006', 'Retired', 'Runner-up in his last Ferrari season'),
                ('2012', 'Last podium, with Mercedes', 'Third in Valencia during his comeback')],
    footer='Data: Jolpica F1. Signature: Wikimedia Commons (CC0). Helmet photo: Wikimedia Commons.', height=1850),
'lauda': dict(
    id='lauda', file='DriverLauda', code='LAU', color='#DC2B31',
    sub='1949–2019 · Ferrari, McLaren, Brabham',
    facts=[('Nationality', 'Austrian'), ('Born', '22 February 1949'), ('Died', '20 May 2019 (aged 70)'), ('Birthplace', 'Vienna, Austria'),
           ('F1 debut', '1971 Austrian GP'), ('Last race', '1985 Australian GP'), ('Teams', 'March, BRM, Ferrari, Brabham, McLaren')],
    profile=('Niki Lauda came from a wealthy Viennese family that did not want him to race, so he paid his way into Formula 1 with bank loans. '
             'Ferrari signed him for 1974, and he won the title in 1975. In August 1976 he was badly burned in a crash at the Nürburgring, returned to '
             'racing six weeks later and lost the title to James Hunt by one point. He won it again in 1977, retired in 1979 to run his airline, came back '
             'with McLaren in 1982 and won a third title in 1984, by half a point over teammate Alain Prost. Later he was chairman of the Mercedes team.'),
    wiki='https://en.wikipedia.org/wiki/Niki_Lauda',
    number_notes=['Grands Prix started, from Jolpica F1. Points are the points that counted towards the championship; in his era only a driver’s best results counted.'],
    table_notes=['— No points in his first two part seasons with March.'],
    helmet=('lauda-helmet-1970s.webp', 'Niki Lauda’s red Bell helmet from his Ferrari years, with his name on the visor strip',
            CC('Morio', 'https://commons.wikimedia.org/wiki/File:Niki_Lauda_helmet_Museo_Ferrari.jpg', 'CC BY-SA 3.0', BYSA3, 'Ferrari years, Museo Ferrari')),
    junior_title='Before Ferrari',
    junior=[('1968', 'First races', 'Hill climbs in a Mini Cooper'),
            ('1969', 'Formula Vee', None),
            ('1970', 'Formula 3', None),
            ('1971', 'Formula 2 and F1 debut with March', 'Paid for with a bank loan'),
            ('1973', 'BRM', 'Another paid drive; Clay Regazzoni recommended him to Ferrari')],
    highlights=[('1974', 'First win with Ferrari', 'Spanish Grand Prix at Jarama'),
                ('1975', 'First world title', 'Five wins for Ferrari'),
                ('1976', 'Nürburgring crash', 'Back six weeks later at Monza; lost the title by one point'),
                ('1977', 'Second title', 'Then left Ferrari for Brabham'),
                ('1978', 'Won in the Brabham “fan car”', 'Swedish Grand Prix; the car was withdrawn after one race'),
                ('1979', 'Retired', 'Walked away during practice in Canada to run Lauda Air'),
                ('1982', 'Comeback with McLaren', 'Won at Long Beach in his third race back'),
                ('1984', 'Third title', 'By half a point over Alain Prost'),
                ('1985', 'Last win and retirement', 'Dutch Grand Prix at Zandvoort')],
    footer='Data: Jolpica F1. Helmet photo: Wikimedia Commons.', height=1800),
}

# --- 2026 batch: Antonelli, Verstappen, Russell, Leclerc, Hadjar (no helmet photos yet) ---
SPECS.update({
'antonelli': dict(
    id='antonelli', file='DriverAntonelli', code='ANT', color='#1FC7B0', ink='#0b3b35',
    sub='Mercedes · #12 · 2026 World Champion',
    facts=[('Nationality', 'Italian'), ('Born', '25 August 2006 (age 20)'), ('Birthplace', 'Bologna, Italy'),
           ('F1 debut', '2025 Australian GP'), ('Team', 'Mercedes (since 2025)'), ('Number', '12')],
    profile=('Kimi Antonelli, born in Bologna, joined the Mercedes junior programme in 2019 while still in karting. '
             'He won four single-seater titles in two seasons, then skipped Formula 3 and went straight to Formula 2 in 2024. '
             'Mercedes promoted him to Formula 1 in 2025 to replace Lewis Hamilton, and in his second season he won ten races and the 2026 title, '
             'clinching it in Mexico City at 20 years and 68 days old, the youngest champion in the history of the sport.'),
    wiki='https://en.wikipedia.org/wiki/Kimi_Antonelli',
    number_notes=['Grands Prix started, from Jolpica F1. Points include sprint races.'],
    junior=[('2019', 'Mercedes junior programme', 'Signed while still racing karts'),
            ('2022', 'Italian and ADAC F4 champion', 'Both titles in his first full season in cars, with Prema'),
            ('2023', 'Formula Regional champion', 'Won the Middle East series and the European series'),
            ('2024', 'Formula 2 with Prema', 'Skipped F3; won at Silverstone and Budapest, sixth overall')],
    highlights=[('2025', 'F1 debut in Melbourne', 'Mercedes team-mate to George Russell'),
                ('2025', 'First podium', 'Third in the Canadian Grand Prix'),
                ('2026', 'First pole and first win', 'Both at the Chinese Grand Prix'),
                ('2026', 'Ten wins', 'Including Monaco, Monza and Austin'),
                ('2026', 'World Champion', 'Clinched in Mexico City: the youngest champion ever, at 20')],
    footer='Data: Jolpica F1, after the 2026 season. Youngest-champion age from Kerbside.', height=1700),
'max_verstappen': dict(
    id='max_verstappen', file='DriverVerstappen', code='VER', color='#3B5BBF',
    sub='Red Bull · #3 · 4× World Champion',
    facts=[('Nationality', 'Dutch'), ('Born', '30 September 1997 (age 29)'), ('Birthplace', 'Hasselt, Belgium'),
           ('F1 debut', '2015 Australian GP'), ('Teams', 'Toro Rosso, Red Bull'), ('Number', '3 (2026)')],
    profile=('Max Verstappen, son of former F1 driver Jos Verstappen, was a karting world champion in 2013 and spent a single season in Formula 3 before '
             'Toro Rosso put him in Formula 1 in 2015 at 17, the youngest driver ever to start a Grand Prix. Promoted to Red Bull in 2016, he won on his first '
             'race for the team. He won four titles in a row from 2021 to 2024, including a record 19 wins in 2023, lost the 2025 title by two points, '
             'and finished runner-up again in 2026 with five wins.'),
    wiki='https://en.wikipedia.org/wiki/Max_Verstappen',
    number_notes=['Grands Prix started, from Jolpica F1. Points include sprint races.'],
    junior=[('2013', 'Karting world champion', 'KZ class; also European champion'),
            ('2014', 'European Formula 3', 'Ten wins, third overall in his only car season before F1'),
            ('2014', 'Red Bull junior', 'Signed during his F3 season')],
    highlights=[('2015', 'Debut at 17 with Toro Rosso', 'The youngest Grand Prix starter ever'),
                ('2016', 'Won on his Red Bull debut', 'Spanish Grand Prix, the youngest winner at 18'),
                ('2019', 'First pole', 'Hungarian Grand Prix'),
                ('2021', 'First world title', 'Decided at the final race in Abu Dhabi'),
                ('2023', '19 wins in one season', 'His third title; a record for one season'),
                ('2024', 'Fourth title in a row', ''),
                ('2025', 'Runner-up by two points', 'Lando Norris won the title'),
                ('2026', 'Runner-up again', 'Five wins, including the finale in Abu Dhabi')],
    footer='Data: Jolpica F1, after the 2026 season.', height=1800),
'russell': dict(
    id='russell', file='DriverRussell', code='RUS', color='#1FC7B0', ink='#0b3b35',
    sub='Mercedes · #63',
    facts=[('Nationality', 'British'), ('Born', '15 February 1998 (age 28)'), ('Birthplace', 'King’s Lynn, England'),
           ('F1 debut', '2019 Australian GP'), ('Teams', 'Williams, Mercedes'), ('Number', '63')],
    profile=('George Russell won the GP3 title in 2017 and Formula 2 in 2018 as a Mercedes junior, then spent three seasons learning at Williams. '
             'Standing in for Lewis Hamilton at the 2020 Sakhir Grand Prix, he nearly won for Mercedes on his first try. '
             'He joined Mercedes full time in 2022, won his first race in São Paulo that year, and won races again in 2024, 2025 and 2026. '
             'In 2026 he finished third, with three wins, behind his champion team-mate Kimi Antonelli.'),
    wiki='https://en.wikipedia.org/wiki/George_Russell_(racing_driver)',
    number_notes=['Grands Prix started, from Jolpica F1. Points include sprint races.'],
    junior=[('2017', 'GP3 champion', 'Signed by the Mercedes junior programme the same year'),
            ('2018', 'Formula 2 champion', 'Title in his rookie season')],
    highlights=[('2019', 'Debut with Williams', 'Three seasons with the team'),
                ('2020', 'Mercedes stand-in at Sakhir', 'Replaced Hamilton and led until a pit-stop mix-up and a puncture'),
                ('2021', 'First podium', 'Second in the rain-shortened Belgian Grand Prix'),
                ('2022', 'First pole and first win', 'Pole in Hungary; win in São Paulo'),
                ('2026', 'Third in the championship', 'Wins in Australia, Austria and Azerbaijan')],
    footer='Data: Jolpica F1, after the 2026 season.', height=1750),
'leclerc': dict(
    id='leclerc', file='DriverLeclerc', code='LEC', color='#DC2B31',
    sub='Ferrari · #16',
    facts=[('Nationality', 'Monégasque'), ('Born', '16 October 1997 (age 29)'), ('Birthplace', 'Monte Carlo, Monaco'),
           ('F1 debut', '2018 Australian GP'), ('Teams', 'Sauber, Ferrari'), ('Number', '16')],
    profile=('Charles Leclerc won GP3 in 2016 and Formula 2 in 2017, both in his first season, as a member of the Ferrari Driver Academy. '
             'After one year at Sauber he joined Ferrari in 2019 and won at Spa and Monza that summer. He was runner-up in 2022, '
             'won his home Grand Prix in Monaco in 2024, and is one of the strongest qualifiers of his era. '
             'In 2026 he won the British Grand Prix and finished sixth, alongside Lewis Hamilton.'),
    wiki='https://en.wikipedia.org/wiki/Charles_Leclerc',
    number_notes=['Grands Prix started, from Jolpica F1. Points include sprint races.'],
    table_notes=['Disqualified from the 2025 Chinese Grand Prix: his car was under the minimum weight.'],
    junior=[('2016', 'GP3 champion', 'Joined the Ferrari Driver Academy the same year'),
            ('2017', 'Formula 2 champion', 'Title in his rookie season')],
    highlights=[('2018', 'Debut with Sauber', 'Points in ten races'),
                ('2019', 'First pole, first wins', 'Pole in Bahrain; wins at Spa and Monza for Ferrari'),
                ('2022', 'Runner-up', 'Three wins, second to Verstappen'),
                ('2024', 'Home win in Monaco', 'Third in the championship'),
                ('2026', 'British Grand Prix win', 'Sixth in the championship')],
    footer='Data: Jolpica F1, after the 2026 season.', height=1800),
'hadjar': dict(
    id='hadjar', file='DriverHadjar', code='HAD', color='#3B5BBF',
    sub='Red Bull · #6',
    facts=[('Nationality', 'French'), ('Born', '28 September 2004 (age 22)'), ('Birthplace', 'Paris, France'),
           ('F1 debut', '2025 Australian GP'), ('Teams', 'Racing Bulls, Red Bull'), ('Number', '6')],
    profile=('Isack Hadjar caught Red Bull’s eye with a Formula Regional win in Monaco in 2021 and joined its junior team in 2022. '
             'He finished runner-up in Formula 2 in 2024, nicknamed “le Petit Prost” in France, and made his F1 debut with Racing Bulls in 2025, '
             'where he took a first podium at Zandvoort. Promoted to Red Bull alongside Max Verstappen for 2026, he finished eighth, '
             'took three podiums and ended the season with pole position in Abu Dhabi.'),
    wiki='https://en.wikipedia.org/wiki/Isack_Hadjar',
    number_notes=['Grands Prix started, from Jolpica F1, which counts his 2025 Melbourne debut (he crashed on the formation lap). Points include sprint races.'],
    junior=[('2021', 'Formula Regional European', 'Rookie champion, fifth overall; won in Monaco'),
            ('2022', 'Red Bull junior, FIA F3', 'Four wins, fourth overall'),
            ('2024', 'Formula 2 runner-up', 'Four feature-race wins with Campos')],
    highlights=[('2025', 'Debut with Racing Bulls', 'Melbourne, the first of 24 races that year'),
                ('2025', 'First podium', 'Third in the Dutch Grand Prix'),
                ('2026', 'Promoted to Red Bull', 'Team-mate to Max Verstappen'),
                ('2026', 'First pole', 'Abu Dhabi, the season finale')],
    footer='Data: Jolpica F1, after the 2026 season.', height=1700),
})
