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

# Rounds 7, 8, 10, 11, 12 (found 5 Dec 2026). Lollipopman made no Belgian GP 2026 episode.
VIDEOS.update({
7: {'highlights': (YT + 'Ey8j_BlLvFM', '8:02 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula 1 GRANDE HAMILTON. Polacy wygrywają w Le Mans. Russell znów pokonany!', 'Live after the race, 14 Jun · 52:58 · in Polish', YT + 'LBqLzHbAWN4'),
    ('Poland', 'MJ', MJ, 'Hamilton powalczy o tytuł? | Wstyd dla F1 | Mercedes musi zareagować', '15 Jun · 23:00 · in Polish', YT + '46uJHThP6H8'),
    ('Poland', 'MG', MG, 'Hamilton wygrywa w wielkim stylu / Pech Antonellego / Alonso odejdzie z Astona?', '15 Jun · 26:20 · in Polish', YT + 'sE1RhUwjwvM'),
    ('Poland', 'MS', MS, 'Sokolim Okiem #151: Kulisy triumfu Hamiltona, sagi wokół GP Monako i ADUO', '18 Jun · 34:55 · in Polish', YT + 'pvI4aX7bEO0'),
    LC('Hammertime | Barcelona GP 2026', '9:09 · animated, no language needed', '3hYbOhE8fhA')]},
8: {'highlights': (YT + 'usP9O0zFVaA', '8:08 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula 1 – GP Austrii! Stracone zwycięstwo Verstappena! Czy odejdzie z Red Bulla? Comeback Russella', 'Live after the race, 28 Jun · 52:12 · in Polish', YT + 'AOrE61B1pVk'),
    ('Poland', 'MJ', MJ, 'Spryt czy pomoc od sędziów? | Gdzie tempo Ferrari!? | Błędy Antonellego', '28 Jun · 24:23 · in Polish', YT + 'zL9x30c4w-0'),
    ('Poland', 'MG', MG, 'Verstappen znów w grze / Kontrowersje wokół Russella / Co zawiodło w Ferrari?', '29 Jun · 25:36 · in Polish', YT + '6hrRr7B1RjU'),
    ('Poland', 'MS', MS, 'Sokolim Okiem #152: Cwany George i szybki Kimi', '1 Jul · 33:11 · in Polish', YT + 'rB22rFDwOLg'),
    LC('Peak Pace | Austrian GP 2026', '7:37 · animated, no language needed', 'QA6Lb566wAk')]},
10: {'highlights': (YT + 'I6RfOY_7leA', '8:07 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula 1 – GP Belgii krok od sensacji… ale wygrał faworyt. Patologia F1 obnażona na Spa', 'Live after the race, 19 Jul · 44:36 · in Polish', YT + 'nEGYuH_Dqd0'),
    ('Poland', 'MJ', MJ, 'Ile winy Russella? | Hamilton sam sobie winny | Czym zaimponował Antonelli w GP Belgii?', '19 Jul · 21:24 · in Polish', YT + 'H5WZVWQQ39Q'),
    ('Poland', 'MG', MG, 'Antonelli wytrzyma presję? / Russell nie wie co się dzieje / F1 walczy z algorytmami', '20 Jul · 27:08 · in Polish', YT + '4xRg5fR4-CU'),
    ('Poland', 'MS', MS, 'Sokolim Okiem #155: Kłopoty, kłopoty George’a Russella', '20 Jul · 35:18 · in Polish', YT + 'zDVi-66g3ZY')]},
11: {'highlights': (YT + '_JeaXt_3Mhc', '8:15 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula 1 – GP Węgier: Ferrari zmarnowało zwycięstwo? McLaren wykiwał Piastriego? Bahrajn w Malezji', 'Live after the race, 26 Jul · 47:32 · in Polish', YT + 'QMlDWnQQj9g'),
    ('Poland', 'MJ', MJ, 'Dlaczego Hamilton zjechał? | Jak odżył Norris? | Wraca Malezja…ale nie tylko?', '26 Jul · 28:57 · in Polish', YT + 'VGZ0YS7lFOw'),
    ('Poland', 'MG', MG, 'Genialne tempo Norrisa / Ferrari zawaliło wyścig / Russell wciąż pechowy', '26 Jul · 28:37 · in Polish', YT + 'CwsLnUd6EyY'),
    ('Poland', 'MS', MS, 'Sokolim Okiem #156: Emocje przed letnią przerwą', '27 Jul · 30:21 · in Polish', YT + 'l6okemNai1I'),
    LC('Revolution | Hungarian GP 2026', '9:09 · animated, no language needed', 'lp6LWqq-Bko')]},
12: {'highlights': (YT + '3OMLs3yI-KE', '8:09 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formuła 1 - Leclerc wykiwany przez Ferrari? Wielki dzwon Verstappena! Antonelli liderem Mercedesa', 'Live after the race, 23 Aug · 1:15:57 · in Polish', YT + 'jxla423nmR4'),
    ('Poland', 'MJ', MJ, 'Dlaczego Russell to akceptuje? | Wściekły Hamilton | Norris włączy się do walki o tytuł?', '23 Aug · 24:04 · in Polish', YT + '4rdpEJrjS1o'),
    ('Poland', 'MG', MG, 'Russell ma żal za polecenia zespołowe? / Hamilton wściekły na Ferrari / Kosztowny błąd Maxa', '24 Aug · 27:45 · in Polish', YT + 'hf-ar7KrRW4'),
    ('Poland', 'MS', MS, 'Sokolim Okiem #161: Rozpędzony McLaren, polecenia zespołowe w Mercedesie i Ferrari', '25 Aug · 29:20 · in Polish', YT + 'SJ-P_Qao6g4'),
    LC('The Last Race Review | Dutch GP 2026', '8:24 · animated, no language needed', 'u5v6bzeboFw')]},
})

# Rounds 13-17 (found 5 Dec 2026). Lollipopman made an episode only for Malaysia; Sokolim Okiem had no episode about Madrid or Baku.
VIDEOS.update({
13: {'highlights': (YT + 'uptj3to1l7o', '8:21 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula 1 – Mistrz Antonelli pogrążył Russella i zmiótł Ferrari! Leclerc wstrząśnięty w GP Włoch', 'Live after the race, 6 Sep · 1:11:18 · in Polish', YT + '8srT4yyzXM0'),
    ('Poland', 'MJ', MJ, 'Hamilton uderza w Ferrari. Leclerc miał problem ze wzrokiem. Załatwili Russella w GP Włoch?', '6 Sep · 26:29 · in Polish', YT + 'J1RU1YAsaGk'),
    ('Poland', 'MG', MG, 'Włosi pokochali Kimiego / Smutek w Ferrari / Verstappen bez szans na zwycięstwa?', '7 Sep · 23:56 · in Polish', YT + 'izvOE5zxVeM'),
    ('Poland', 'MS', MS, 'Sokolim Okiem #163: Grande Kimi!', '7 Sep · 33:05 · in Polish', YT + '4EVFXzn2kMk')]},
14: {'highlights': (YT + 'NK7AfP_wi8M', '8:05 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula 1 – Antonelli na farcie. Verstappen: mogę naprawić Madring. Leclerc vs Hamilton: komentarz', 'Live after the race, 13 Sep · 49:58 · in Polish', YT + 'J8SDi6JIntQ'),
    ('Poland', 'MJ', MJ, 'Wstyd dla Formuły 1 | “NIE ZATRZYMAMY ICH” | Norris proponuje zmienę przepisów', '13 Sep · 25:15 · in Polish', YT + 'JPW3Jiah-Gc'),
    ('Poland', 'MG', MG, 'Norris stracił zwycięstwo / Znamy wady Madringu / Jak Russell znosi porażki?', '14 Sep · 23:56 · in Polish', YT + '_r6BLEYIOTk')]},
15: {'highlights': (YT + 'I9oahfzac0I', '8:07 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula 1: Wielki comeback Hadjara, Verstappen włos od zwycięstwa. Żenujący Colapinto i Lindblad', 'Live after the race, 26 Sep · 1:03:44 · in Polish', YT + '2mSsAJhNEys'),
    ('Poland', 'MJ', MJ, 'Wściekły Norris | Kto podmienił Antonellego? | Verstappen stracił ostatnią szansę?', '26 Sep · 18:10 · in Polish', YT + 'Tn8x_W0LqaQ'),
    ('Poland', 'MG', MG, 'Norris wściekły na Colapinto / Russell niepokonany / Alonso traci nadzieję', '27 Sep · 22:59 · in Polish', YT + 'RH2ct-Ve0vQ')]},
16: {'highlights': (YT + 'U-V7IfBwN1I', '8:07 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula1: Verstappen i Red Bull wracają do gry! Mistrz Hamilton i wtopa Ferrari. Antonelli już TO ma', 'Live after the race, 4 Oct · 1:09:16 · in Polish', YT + '4s646_osf5g'),
    ('Poland', 'MJ', MJ, 'Chaos w Malezji! Dlaczego nie działały bolidy? Verstappen bez auta z papieru!', '4 Oct · 19:08 · in Polish', YT + 'zz_C9oWJA3s'),
    ('Poland', 'MG', MG, 'Gigantyczne zamieszanie w Malezji / Dlaczego bolidy traciły moc? / Problemy strategiczne Ferrari', '4 Oct · 24:59 · in Polish', YT + 'kwkAFWAZQvM'),
    ('Poland', 'MS', MS, 'Sokolim Okiem #167: Farsa i trzej królowie', '7 Oct · 26:14 · in Polish', YT + 'SAE6FMNOS5M'),
    LC('Software bugs at the Bahrain GP 2026 in Malaysia', '4:40 · animated, no language needed', 'E_0_b1ArlqA')]},
17: {'highlights': (YT + 'ohgEehLtucc', '8:02 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula1: Verstappen dominator! Smutki Hamiltona. Teletubisie Wolffa. Antonelli KROK od tytułu!', 'Live after the race, 11 Oct · 1:04:14 · in Polish', YT + 'QSvGYCSYvDs'),
    ('Poland', 'MJ', MJ, 'Wściekłość na Norrisa |Wypaczone wyniki | Problem Antonellego | GP Singapuru', '11 Oct · 20:22 · in Polish', YT + 'u0p3ovVoYIM'),
    ('Poland', 'MG', MG, 'Verstappen niepokonany / Hamilton pod obserwacją lekarzy / Poważne rozmowy w McLarenie', '11 Oct · 17:01 · in Polish', YT + 'OzjQdfs9M2c'),
    ('Poland', 'MS', MS, 'Sokolim Okiem #168: F1 w Afryce, Kimi o krok od tytułu', '14 Oct · 30:13 · in Polish (Singapore after the Africa topic)', YT + '3S5e3eqZOno')]},
})

# Rounds 18-22 (found 5 Dec 2026). Lollipopman made no episodes for these races; Sokolim Okiem had none about São Paulo or Qatar (#174 previews Abu Dhabi).
VIDEOS.update({
18: {'highlights': (YT + 'srLm23RUAH0', '8:03 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula 1: Antonelli (prawie) mistrzem świata. Hamilton pukał do Red Bulla! Czemu Russell przegrał', 'Live after the race, 25 Oct · 58:28 · in Polish', YT + 'a4sosoSDyBg'),
    ('Poland', 'MJ', MJ, 'Alonso wściekły na poziom kierowców | Co się stało na starcie? | Antonelli zaraz to zrobi!', '26 Oct · 20:14 · in Polish', YT + 'ZP9Nxrt5TbE'),
    ('Poland', 'MG', MG, 'Verstappen: To niedopuszczalne! / Russell wytrzyma presję? / Alonso krytykuje Albona', '26 Oct · 26:32 · in Polish', YT + 'fqGEKd6IG4I'),
    ('Poland', 'MS', MS, 'Sokolim Okiem #170: Jeszcze dwa punkty', '28 Oct · 28:12 · in Polish', YT + 'M8KS-jFOGTs')]},
19: {'highlights': (YT + 'tIiRK7hKScU', '8:08 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula1: GP Meksyku – płacze Hamiltona, mistrzostwo Antonellego, zmarnowana przewaga Ferrari', 'Live after the race, 1 Nov · 1:05:44 · in Polish', YT + 'qk4pCJre52U'),
    ('Poland', 'MJ', MJ, 'Hamilton atakuje Leclerca! | Antonelli napisał historię. | “Rękoczynów nie było” - Haas szokuje', '2 Nov · 25:23 · in Polish', YT + 'KddGmlct0TQ'),
    ('Poland', 'MG', MG, 'Hamilton oburzony jazdą Leclerca / Mamy najmłodszego mistrza / Russell mocno przeżywa porażkę', '2 Nov · 28:26 · in Polish', YT + 'hOEQxb6BCec'),
    ('Poland', 'MS', MS, 'Sokolim Okiem #171: Nowy mistrz świata, GP MAXyku, zamieszanie w Ferrari i Haasie', '4 Nov · 36:46 · in Polish', YT + '4h1sNwU-dPg')]},
20: {'highlights': (YT + 'lkb5kqDJYXk', '8:12 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula 1: Mercedes – mistrzowie mimo woli. Czemu Kubica zostawia żółte Ferrari. Odlot Toto Wolffa', 'Live after the race, 8 Nov · 1:01:59 · in Polish', YT + 'X-hGqNrbtbM'),
    ('Poland', 'MJ', MJ, 'Kubica odchodzi - zespół milczał | Leclerc z karą! | Zaskakująca wypowiedź Verstappena', '9 Nov · 23:54 · in Polish', YT + 'vS-rfVP-91w'),
    ('Poland', 'MG', MG, 'Tajemniczy milion Vasseura / Kimi walczy z bolidem / Bearman negocjuje z Ferrari', '9 Nov · 24:53 · in Polish', YT + 'AiFqTFlOeDg')]},
21: {'highlights': (YT + 'Vyk_6bNm7lo', '8:14 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula 1: Yoyo racing jest OK! Leclerc przesadził. Russell zaorany.  Max pokazał, kto rządzi w F1', 'Live after the race, 22 Nov · 1:14:12 · in Polish', YT + 'SnHfxz7s2U0'),
    ('Poland', 'MJ', MJ, 'Vasseur wściekły na Leclerca. Verstappen wyśmiewa Russella. Dziwne GP w Vegas!', '22 Nov · 23:11 · in Polish', YT + 'JwDeVyfN7bE'),
    ('Poland', 'MG', MG, 'Verstappen: George nie dorasta do mojego poziomu / Vasseur wściekły na Leclerka', '22 Nov · 26:44 · in Polish', YT + 'o3udsSWESGE'),
    ('Poland', 'MS', MS, 'Sokolim Okiem #173: Szaleństwo w Las Vegas, konflikty, przyspieszony powrót V8', '25 Nov · 48:05 · in Polish', YT + 'vVL1kcys_Ag')]},
22: {'highlights': (YT + 'G_FfByX4QBI', '8:10 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula 1: Powrót dominacji Mercedesa! Wszystkie kolizje Russella z Verstappenem. George skończony?', 'Live after the race, 29 Nov · 1:11:39 · in Polish', YT + 'W_EiYpwFTwY'),
    ('Poland', 'MJ', MJ, 'Dobroć vs kalkulacja Kimiego | Leclerc chciał wyjaśnień | Żenujący wyścig', '29 Nov · 21:37 · in Polish', YT + 'z6POLxgGhMA'),
    ('Poland', 'MG', MG, 'Pech Russella / Bezsensowna jazda Leclerca / Uszkodzenia Maxa', '29 Nov · 24:56 · in Polish', YT + '9dbMgu8gzbU')]},
})

# Round 23: videos added as they come out.
VIDEOS.update({23: {'highlights': (YT + 'gYVEQWkpIMA', '8:12 · FORMULA 1'), 'journal': [
    ('Poland', 'CG', CG, 'Formula 1: Wygrał prawdziwy THE GOAT! Musk zaorał Hamiltona? Tymek Kucharczyk pojedzie w Barbórce!', 'Live after the race, 6 Dec · 1:16:47 · in Polish', YT + 'rWfOkX6ASNk'),
    ('Poland', 'MJ', MJ, 'Max o Piastrim - „inaczej byłby w bandzie” | Kara, Mclaren traci! | Leclerc zdradził swoją słabość', '6 Dec · 24:23 · in Polish', YT + 'g6aBjKQ1tK8'),
    ('Poland', 'MG', MG, 'Sędziowie zdecydują o klasyfikacji / Super Max powrócił / Niespodzianka dla Kimiego', '6 Dec · 25:01 · in Polish', YT + 'S1STmZCtdDw')]}})
