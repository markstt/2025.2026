"""1. uzdevums (38 punkti).

Izvēlētajā programmēšanas valodā izstrādā programmu, kas realizē turpmāk norādītos uzdevumus. Savu programmu raksti vienā datnē. Ievēro norādītos izvades piemērus un norādītos klašu, metožu un objektu nosaukumus. Tāpat ievēro klašu, metožu, procedūru, funkciju, atribūtu, objektu, mainīgo nosaukumu un datu tipu atbilstību labās prakses principiem.

Pievieno savas programmas pirmkoda datni un uzraksti izvēlētās programmēšanas valodas nosaukumu un versiju. Datnes nosaukuma veidošanas principu sk. attēlā zemāk.



1.1. uzdevums.

Izveido klasi „Gramata” (1 punkts), kurai ir šādi atribūti (iekavās ir norādīti datu piemēri objektam, kas turpmāk būs jāveido) (1 punkts):

nosaukums – obligātais atribūts („Epifānijas”);
lappušu skaits – obligātais atribūts (304);
ISBN jeb starptautisks grāmatas identifikators – obligātais atribūts (9789934036101);
autors (Imants Ziedonis);
žanrs (dzeja);
izdošanas gads (2022);
pieejamības statuss (pieejama).
1.2. uzdevums.

Izveido klasei „Gramata” konstruktoru, kas, ja visi klases atribūti ir norādīti, izveido konkrētas grāmatas objektu (1 punkts) un izvada atbilstošu ziņojumu (1 punkts). Ja objektam netiek norādīts kāds no obligātajiem atribūtiem, tam(tiem) tiek piešķirtas noklusētās vērtības (iekavās ir norādīti datu piemēri) (2 punkti):

nosaukums (Nav norādīts);
lappušu skaits (0);
ISBN (Nav norādīts).
Izvades piemērs:

Grāmata "Epifānijas" ir veiksmīgi izveidota.
1.3. uzdevums.

Izveido klases „Gramata” objektu „epifanijas”, kas satur norādīto informāciju (1 punkts):

nosaukums: „Epifānijas”;
lappušu skaits: 304;
ISBN: 9789934036101;
autors: Imants Ziedonis;
žanrs: dzeja;
izdošanas gads: 2022;
ieejamības statuss: pieejama.
1.4. uzdevums.

Izveido klasei „Gramata” metodi „izvadit()”, kas izvada konkrētās grāmatas autoru, nosaukumu un izdošanas gadu atbilstoši izvades piemēram (1 punkts). Izmantojot šo metodi, atbilstoši piemēram izvadi grāmatas „epifanijas” datus (1 punkts).

Izvades piemērs:

Grāmatas autors: Imants Ziedonis
Grāmatas nosaukums: "Epifānijas"
Grāmatas izdošanas gads: 2022
1.5. uzdevums.

Izveido klasei „Gramata” metodi „aprekinat(kaveto_dienu_skaits)”, kas aprēķina un atgriež grāmatas nodošanas termiņa kavējuma maksu pēc šādas formulas (2 punkti): "". Rezultātu noapaļo līdz diviem cipariem aiz komata (1 punkts). Izmantojot šo metodi, aprēķini un atbilstoši piemēram izvadi grāmatas „epifanijas” kavējuma maksu, ja tā ir nodota piecas dienas pēc termiņa (1 punkts).

Izvades piemērs:

Grāmatas "Epifānijas" kavējuma maksa ir 15,20 EUR.
1.6. uzdevums.

Izveido klases „Gramata” apakšklasi „Fantazija” fantāzijas žanra grāmatām (1 punkts).

1.7. uzdevums.

Izveido apakšklases „Fantazija” objektu „harijs”, kas satur norādīto informāciju (1 punkts)

nosaukums: „Harijs Poters un Filozofu akmens”;
lappušu skaits: 223;
ISBN: 9780747532699;
autors: Dž. K. Roulinga;
žanrs: fantāzija;
izdošanas gads: 1997;
pieejamības statuss: pieejama.
1.8. uzdevums.

Apakšklasē „Fantazija” pārraksti virsklases metodi „aprekinat”, kas aprēķina un atgriež fantāzijas žanra grāmatas nodošanas termiņa kavējuma maksu pēc šādas formulas (2 punkti): "kavējuma maksa fantāzijas žanra grāmatām = [kavējuma maksa kā parastajai grāmatai] + [1 % no kavējuma maksas kā parastajai grāmatai]". Rezultātu noapaļo līdz diviem cipariem aiz komata (1 punkts). Izmantojot šo metodi, aprēķini un atbilstoši piemēram izvadi grāmatas „harijs” kavējuma maksu, ja tā ir nodota desmit dienas pēc termiņa (1 punkts).

Izvades piemērs:

Grāmatas "Harijs Poters un Filozofu akmens" kavējuma maksa ir 22,52 EUR.
1.9. uzdevums.

Izveido klasi „GramatuKatalogs” (1 punkts), kuras konstruktorā ir viens atribūts „gramatas”, kas paredzēts vairāku dažādu grāmatu objektu uzglabāšanai (2 punkti).

1.10. uzdevums.

Izveido klases „GramatuKatalogs” objektu „katalogs” (1 punkts).

1.11. uzdevums.

Izveido klasei „GramatuKatalogs” metodi „pievienot(gramata)” (1 punkts), kas pievieno jaunu grāmatu katalogā (1 punkts) un izvada atbilstošu ziņojumu, ja grāmata ir veiksmīgi pievienota (1 punkts). Izmantojot šo metodi, pievieno katalogam grāmatu objektus „epifanijas” un „harijs” (2 punkti).

Izvades piemērs, ja grāmata ir veiksmīgi pievienota:

Grāmata "Harijs Poters un Filozofu akmens" ir veiksmīgi pievienota.
1.12. uzdevums.

Izveido klasei „GramatuKatalogs” metodi „atjauninat_statusu(ISBN, jauns_statuss)” (1 punkts), kas pēc norādītā ISBN atjaunina grāmatas pieejamības statusu (1 punkts) un izvada atbilstošu ziņojumu, ja statuss ir veiksmīgi atjaunināts (1 punkts) vai ja prasītā grāmata nav atrasta katalogā (1 punkts). Izmantojot šo metodi, atjaunini grāmatas „harijs” pieejamības statusu uz „nav pieejama” (1 punkts).

Izvades piemērs, ja statuss ir veiksmīgi atjaunināts:

Grāmatai ar ISBN "9780747532699" statuss ir atjaunināts uz "nav pieejama".
Izvades piemērs, ja prasītā grāmata nav atrasta katalogā:

Grāmata ar ISBN "9780747532698" nav atrasta katalogā.
1.13. uzdevums.

Izveido klasei „GramatuKatalogs” metodi „nonemt(ISBN)” (1 punkts), kas pēc norādītā ISBN dzēš grāmatu no kataloga (1 punkts) un izvada atbilstošu ziņojumu, ja grāmata ir veiksmīgi nodzēsta no kataloga (1 punkts) vai ja prasītā grāmata nav atrasta katalogā (1 punkts). Izmantojot šo metodi, dzēš grāmatu „epifanijas” no kataloga (1 punkts).

Izvades piemērs, ja grāmata ir veiksmīgi nodzēsta no kataloga:

Grāmata ar ISBN "9789934036101" ir veiksmīgi nodzēsta no kataloga."""

"""
1.1. uzdevums.

Izveido klasi „Gramata” (1 punkts), kurai ir šādi atribūti (iekavās ir norādīti datu piemēri objektam, kas turpmāk būs jāveido) (1 punkts):

nosaukums – obligātais atribūts („Epifānijas”);
lappušu skaits – obligātais atribūts (304);
ISBN jeb starptautisks grāmatas identifikators – obligātais atribūts (9789934036101);
autors (Imants Ziedonis);
žanrs (dzeja);
izdošanas gads (2022);
pieejamības statuss (pieejama).


nosaukums (Nav norādīts);
lappušu skaits (0);
ISBN (Nav norādīts).
Izvades piemērs:
"""
class Gramata:
    def __init__(self, nosaukums="Nav norādīts",
                 skaits=0,
                 isbn="Nav norādīts",
                 autors="Nav norādīts",
                 zanrs="Nav norādīts",
                 gads=0,
                 statuss="Nav norādīts"):

        self.nosaukums = nosaukums
        self.skaits = skaits
        self.isbn = isbn
        self.autors = autors
        self.zanrs = zanrs
        self.gads = gads
        self.statuss = statuss
    
    def paradit_informaciju(self):
        print("Nosaukums:", self.nosaukums)
        print("Lappušu skaits:", self.skaits)
        print("ISBN:", self.isbn)
        print("Autors:", self.autors)
        print("Žanrs:", self.zanrs)
        print("Izdošanas gads:", self.gads)
        print("Statuss:", self.statuss)
    def izvadit(self):
        print("                               ")
        print("Autors: ", self.autors)
        print("Nosaukums:" , self.nosaukums)
        print("Gads:", self.gads)
    def aprekinat(self, kaveto_dienu_skaits):
        if kaveto_dienu_skaits >= 5:
            kavejuma_maksa = self.skaits * 0.01 * kaveto_dienu_skaits
            return round(kavejuma_maksa,2)
        return("Ja kaverets mazak par 5 dienam maksa neņemas")

    

epifanijas = Gramata(
    "Epifānijas",
    304,
    "9789934036101",
    "Imants Ziedonis",
    "dzeja",
    2022,
    "pieejama"
)
epifanijas.paradit_informaciju()
epifanijas.izvadit()
maksa = epifanijas.aprekinat(5)
print(f'Grāmatas "{epifanijas.nosaukums}" kavējuma maksa ir {maksa} EUR.')

class Fantazija(Gramata):
    def aprekinat(self, kaveto_dienu_skaits):
        if kaveto_dienu_skaits >= 10:
            kavejuma_maksa = super().aprekinat(kaveto_dienu_skaits)
            kavejumaMaksaFantazijazanrs = kavejuma_maksa * 1.01 
            return round(kavejumaMaksaFantazijazanrs,2)
        return("Ja kaverets mazak par 10 dienam maksa neņemas")

    

    pass

harijs = Fantazija(
    "Harijs Poters un Filozofu akmens",
    223,
    "9780747532699",
    "Dž. K. Roulinga",
    "fantāzija",
    1997,
    "pieejama"
)
maksa = harijs.aprekinat(10)
print(f'Grāmatas "{harijs.nosaukums}" kavējuma maksa ir {maksa} EUR.')
class GramatuKatalogs:
    def __init__(self):
        self.gramatas = [] 
    def pievienot(self, gramata):
        self.gramatas.append(gramata)
        print(f'Grāmata "{gramata.nosaukums}" ir veiksmīgi pievienota')
    def atjauninat_statusu(self,isbn,jauns_status):
        for gramata in self.gramatas:
            if gramata.isbn == isbn:
                gramata.statuss = jauns_status
                print(f'Grāmatai ar ISBN "{gramata.isbn}" statuss ir atjaunināts uz "{jauns_status}"')
                return
            print(f'Grāmata ar ISBN "{gramata.isbn}" nav atrasta katalogā.')
    def nonemt(self,isbn):
        for gramata in self.gramatas:
            if gramata.isbn == isbn:
                self.gramatas.remove(gramata)
            print(f'Grāmatai ar ISBN "{gramata.isbn}" ir veiksmīgi nodzēsta no kataloga.')
            return
        print(f'Grāmata ar ISBN "{gramata.isbn}" nav atrasta katalogā.')
katalogs = GramatuKatalogs()

katalogs.pievienot(epifanijas)
katalogs.pievienot(harijs)
katalogs.atjauninat_statusu(harijs.isbn,"nav pieejama")
katalogs.nonemt(epifanijas.isbn)