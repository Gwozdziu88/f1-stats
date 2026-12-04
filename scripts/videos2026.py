VIDEOS = {
1: {'highlights': ('https://www.youtube.com/watch?v=lL_d84cN1UY', '8:11 · FORMULA 1'),
    'journal': [('Animated summary', 'LC', 'Lollipopman Comics', 'Australian GP 2026 | Highlights | Comedy', '6:56 · animated, no language needed', 'https://www.youtube.com/watch?v=04O1qGMO7Aw')]},
6: {'highlights': ('https://www.youtube.com/watch?v=ipOT9ruRobc', '8:20 · FORMULA 1'),
    'journal': [('Animated summary', 'LC', 'Lollipopman Comics', 'Penalty Principality | Monaco GP 2026', '6:56 · animated, no language needed', 'https://www.youtube.com/watch?v=VIGYvJyClH8')]},
9: {'highlights': ('https://www.youtube.com/watch?v=rnjmSOUYVp8', '8:14 · FORMULA 1'),
    'journal': [('Animated summary', 'LC', 'Lollipopman Comics', 'The Philosopher’s Silverstone | British GP 2026', '8:28 · animated, no language needed', 'https://www.youtube.com/watch?v=nUGQJM-9w6c')]},
}
VIDEOS[1]['journal'] = [
 ('Poland', 'CG', 'Cezary Gutowski · Cezary Gutowski o Formule 1', 'Formuła 1: Kraksy, awarie i jojo-ściganie. Tak działa nowa F1! Grande Strategia i mega debiutant!', 'Live after the race · in Polish', 'https://www.youtube.com/watch?v=U2qwyCVjeKc'),
 ('Poland', 'MJ', 'Maciej Jermakow · Ósmy bieg', 'Embarrassing moments in Australia | “We’ll catch up with Mercedes!” | Maciej Gładysz is brilliant…', 'After the race · in Polish (title as YouTube shows it auto-translated)', 'https://www.youtube.com/watch?v=KeLY7QBcXvk'),
 ('Poland', 'MG', 'Michał Gąsiorowski', 'Kierowcy chcą zmian już po pierwszym GP / Ferrari mogło wygrać? / Audi zaskoczyło kibiców', 'After the race · in Polish', 'https://www.youtube.com/watch?v=nWIBJqUl8BI'),
 ('Poland', 'MS', 'Mikołaj Sokół · Sokolim Okiem', 'Sokolim Okiem #143: Co można zmienić w nowej F1?', 'After the race · in Polish', 'https://www.youtube.com/watch?v=W446S7YsZvs'),
] + VIDEOS[1]['journal']
VIDEOS[6]['journal'] = [
 ('Poland', 'CG', 'Cezary Gutowski · Cezary Gutowski o Formule 1', 'Formula 1: Błędne kary od FIA. Załamka Leclerca, Gaslyego i Russella. Mercedes dostał upgrade ADUO!', 'Live after the race, 7 Jun · 1:04:59 · in Polish', 'https://www.youtube.com/watch?v=xQO6tvEZK4s'),
 ('Poland', 'MJ', 'Maciej Jermakow · Ósmy bieg', 'Wściekły Leclerc! | „Sabotaż” Russella | Szalone GP Monako + konkurs', '7 Jun · 29:43 · in Polish', 'https://www.youtube.com/watch?v=2nYwcelMMXw'),
 ('Poland', 'MG', 'Michał Gąsiorowski', 'Bezbłędny wyścig Kimiego / Wyniki ADUO zaskoczyły wszystkich / Kary za prędkość to pomyłka?', '8 Jun · 30:56 · in Polish', 'https://www.youtube.com/watch?v=OicjVHclQ8I'),
 ('Poland', 'MS', 'Mikołaj Sokół · Sokolim Okiem', 'Sokolim Okiem #150: Zwroty akcji na torze i wokół silników', '11 Jun · 30:12 · in Polish', 'https://www.youtube.com/watch?v=lvtmCcc_eM4'),
] + VIDEOS[6]['journal']
VIDEOS[9]['journal'] = [
 ('Poland', 'CG', 'Cezary Gutowski · Cezary Gutowski o Formule 1', 'Formula 1 – GP W.Brytanii: Karma dorwała Kimiego? Dziwne przypadki Russella. Zwycięstwo Alonso ;)', 'Live after the race, 5 Jul · 1:05:49 · in Polish', 'https://www.youtube.com/watch?v=JLtkedrlH3I'),
 ('Poland', 'MJ', 'Maciej Jermakow · Ósmy bieg', 'Wściekły Verstappen, Russell rozczarowany, Antoneli traci przewagę.', '5 Jul · 28:07 · in Polish', 'https://www.youtube.com/watch?v=SrRLgQBuSGk'),
 ('Poland', 'MG', 'Michał Gąsiorowski', 'Wściekły Antonelli / Verstappen nie chce myśleć o F1 / Ferrari znowu na szczycie', '6 Jul · 27:40 · in Polish', 'https://www.youtube.com/watch?v=quBmyIBn_xM'),
 ('Poland', 'MS', 'Mikołaj Sokół · Sokolim Okiem', 'Sokolim Okiem #153: Zwroty akcji, dziwne werdykty i kolejny triumf Ferrari', '7 Jul · 32:42 · in Polish', 'https://www.youtube.com/watch?v=6-RkfLJKQNM'),
] + VIDEOS[9]['journal']

# Rounds 2-5 (found 4 Dec 2026). Lollipopman made no Japanese GP 2026 episode; Sokolim Okiem had no episode right after Miami.
CG, MJ, MG, MS = 'Cezary Gutowski · Cezary Gutowski o Formule 1', 'Maciej Jermakow · Ósmy bieg', 'Michał Gąsiorowski', 'Mikołaj Sokół · Sokolim Okiem'
YT = 'https://www.youtube.com/watch?v='
LC = lambda title, meta, vid: ('Animated summary', 'LC', 'Lollipopman Comics', title, meta, YT + vid)
VIDEOS.update({
2: {'highlights': (YT + 't8HpVlineX4', '8:14 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formuła 1: Antonelli po raz pierwszy. Wielka walka Ferrari. Tragedia McLarena. Odwołane dwa wyścigi', 'Live after the race, 15 Mar · 1:17:25 · in Polish', YT + 'fg30pNH8CJM'),
    ('Poland', 'MJ', MJ, 'Antonelli walczy o tytuł, a Russell przesadza? Festiwal awarii. Hamilton o sztuczkach Mercedesa.', '15 Mar · 29:40 · in Polish', YT + '5xEvHD8AI50'),
    ('Poland', 'MG', MG, 'Antonelli triumfuje / Verstappen ostrzega świat F1 / 2 GP zostają odwołane', '15 Mar · 25:15 · in Polish', YT + 'xRX7s-MrQ84'),
    ('Poland', 'MS', MS, 'Sokolim Okiem #144: Nie muszę zmieniać zdania', '17 Mar · 32:22 · in Polish', YT + 'qAYraCKLbnQ'),
    LC('Chinese GP 2026 | Highlights | Comedy', '8:58 · animated, no language needed', 'xbK2vM2OCOA')]},
3: {'highlights': (YT + 'oAtYfF0_4-I', '8:09 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formuła 1: Ofiara eco-silników? Pech Bearmana = szczęście Antonellego. Max NAPRAWDĘ chce odejść!', 'Live after the race, 29 Mar · 1:06:28 · in Polish', YT + '9oeS_oF2cqs'),
    ('Poland', 'MJ', MJ, 'Verstappen rozważa odejście. (znowu!) Kierowcy o niebezpieczeństwie. Antonelli zasłużonym liderem?', '29 Mar · 28:36 · in Polish', YT + '69PgR224cO0'),
    ('Poland', 'MG', MG, 'Antonelli liderem mistrzostw / Verstappen ma dość? / Ta kolizja to poważne ostrzeżenie', '29 Mar · 26:20 · in Polish', YT + 'KhR_Dua6iRQ'),
    ('Poland', 'MS', MS, 'Sokolim Okiem #146: Dwa poważne problemy do rozwiązania', '30 Mar · 40:30 · in Polish', YT + 'hMg9bSR4_iM')]},
4: {'highlights': (YT + '5gYys4GL7S0', '8:24 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula 1 Verstappen na łokcie, Sainz płacze, Antonelli - daleko. "V8-ki wrócą na pewno fo F1"', 'Live after the race, 3 May · 1:07:05 · in Polish', YT + 'iHT62cIyx0U'),
    ('Poland', 'MJ', MJ, 'Panika u Russella? Formuła 1 odżyła! Kto powinien wygrać GP Miami', '4 May · 28:09 · in Polish', YT + 'eB-vvUCwE8g'),
    ('Poland', 'MG', MG, 'Mistrzowski wynik Kimiego / McLaren wrócił do gry / Verstappen odblokował moc', '4 May · 30:18 · in Polish', YT + 'HPKNx9TzkrE'),
    LC('Miami GP 2026 | Highlights | Comedy', '6:56 · animated, no language needed', 'OEfowUnLjpA')]},
5: {'highlights': (YT + 'QrRh2vOJQbw', '8:14 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula 1: Złamane serce Russella! Wtopy, płacze i super jazda Antonellego. Max pojechał po Montoi', 'Live after the race, 24 May · 1:02:21 · in Polish', YT + 'npQgCpRD_qI'),
    ('Poland', 'MJ', MJ, 'Wróciły emocje! Ferrari wyśle Verstappena na emeryturę? Oburzenie w Haasie', '25 May · 27:21 · in Polish', YT + 'sZ_UT8WXGyE'),
    ('Poland', 'MG', MG, 'Verstappen odejdzie? / Załamany Russell / Koszmarny występ McLarena', '25 May · 25:13 · in Polish', YT + 'PcE3s38IfDc'),
    ('Poland', 'MS', MS, 'Sokolim Okiem #148: Sezon nabiera rumieńców', '26 May · 32:07 · in Polish', YT + 'nQh4bEX8Hu8'),
    LC('Silver Wars | Canadian GP 2026', '9:19 · animated, no language needed', 'Damx5skEqJg')]},
})
