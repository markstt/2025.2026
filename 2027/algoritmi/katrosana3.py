"""Tu strādā skolas bibliotēkas digitalizācijas projektā. Ir izveidots saraksts, kurā glabājas grāmatu inventāra numuri. Taču dati sistēmā ir saglabāti nejaušā secībā: [1045, 1002, 1098, 1011, 1005].

Pirms grāmatu kataloga publicēšanas dati jāsakārto tā, lai grāmatas būtu sakārtotas pēc inventāra numura augošā secībā, meklēšana būtu vienkāršāka un saraksts būtu loģiski strukturēts.

Tu jau zini, kā darbojas Bubble Sort algoritms. Tas salīdzina divus blakus esošus elementus, vajadzības gadījumā tos samaina vietām un atkārto šo procesu vairākas reizes. Katru reizi lielākais skaitlis tiek novietots saraksta beigās. Taču šī metode veic ļoti daudz mazu apmaiņu – gandrīz katrā solī tiek mainītas blakus esošās vērtības. Tas nozīmē, ka notiek daudz lieku pārvietojumu, un kārtošana kļūst smagnēja un nepārskatāma.

Tieši tāpēc tu izvēlies izmantot Selection Sort algoritmu. Šis algoritms darbojas citādi – tas apskata visu sarakstu, atrod mazāko elementu un novieto to saraksta pirmajā vietā. Pēc tam atkārto to pašu procesu ar atlikušajiem elementiem. Katrā solī tiek sakārtota viena pozīcija, un apmaiņa notiek tikai tad, kad ir atrasts pareizais elements. Darbība kļūst sistemātiska un skaidra –soli pa solim tiek “izvēlēts” pareizs nākamais elements.

Tavs uzdevums ir izveidot Python funkciju, kas sakārto grāmatu inventāra numurus, izmantojot Selection Sort algoritmu.

Jāizveido funkcija def selection_sort(saraksts).

 

Funkcijai jāveic šādas darbības:

·         jāatrod mazākais elements nesakārtotajā daļā;

·         jāapmaina tas ar pašreizējo pozīciju;

·         jāatkārto process, līdz viss saraksts ir sakārtots;

·         nedrīkst izmantot iebūvētās funkcijas sort() vai sorted();

·         jāatgriež sakārtotais saraksts vai jāsakārto tas.

 

Papildu uzdevumi

Saskaiti, cik salīdzinājumu tika veikts algoritma darbības laikā!
Saskaiti, cik apmaiņu tika veikts!
Izvadi aktuālo sarakstu pēc katras ārējā cikla iterācijas!
Papildini funkciju tā, lai tā spētu kārtot numurus arī dilstošā secībā (piemēram, ar parametru reverse=True)!
Aprēķini teorētiski maksimāli iespējamo salīdzinājumu skaitu (n*(n – 1)/2) un salīdzini ar reāli iegūto rezultātu!
Izveido sarakstu ar vismaz 5000 nejaušiem skaitļiem un izmēri algoritma darbības laiku, kāds nepieciešams šī saraksta sakārtošanai!
Salīdzini rezultātus ar rezultātiem, kurus iegūst ar Python iebūvēto funkciju sort(), un apraksti atšķirības ātrdarbībā!"""
import time
import random
start = time.time()
def selection_sort(saraksts, reverse=False):
    
    salidzinajumi = 0
    apmainas = 0

    for i in range(len(saraksts)):
        mazaka_indekss = i

        for j in range(i + 1, len(saraksts)):
            salidzinajumi += 1

            if reverse:
                if saraksts[j] > saraksts[mazaka_indekss]:
                    mazaka_indekss = j
            else:
                if saraksts[j] < saraksts[mazaka_indekss]:
                    mazaka_indekss = j

        if mazaka_indekss != i:
            saraksts[i], saraksts[mazaka_indekss] = saraksts[mazaka_indekss], saraksts[i]
            apmainas += 1

        print("Pec apmainjas:", saraksts)

    print("Sakartots:", saraksts)
    print("Salidzinajumi:", salidzinajumi)
    print("Apmainas:", apmainas)

    return saraksts

saraksts1 = []
for i in range(5000):
    saraksts1.append(random.randrange(1, 5000))
sakums = time.time()
selection_sort(saraksts1)
beigas = time.time()
manssaraksts = [1045, 1002, 1098, 1011, 1005]

selection_sort(manssaraksts)

    