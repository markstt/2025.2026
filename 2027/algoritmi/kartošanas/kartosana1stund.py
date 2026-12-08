"""Tu strādā skolas sporta dienas organizēšanas komandā. Pēc skrējiena rezultātiem ir iegūti skolēnu finiša laiki (sekundēs), taču tie ir pierakstīti nejaušā secībā: points = [78, 45, 92, 60, 85].

Pirms rezultātu publicēšanas ir nepieciešams tos sakārtot tā, lai

pirmais sarakstā būtu ātrākais rezultāts;
pārējie rezultāti sekotu aiz pirmā augošā secībā.
Tavs uzdevums ir izveidot Python programmu, kas sakārto finiša laikus, izmantojot Bubble Sort algoritmu.

Programmai jāspēj

·         secīgi salīdzināt blakus esošos laikus;

·         apmainīt blakus esošos laikus vietām, ja tie nav sakārtoti pareizā secībā;

·         atkārtot iepriekšminēto procesu, līdz visi rezultāti ir sakārtoti vajadzīgajā secībā;

·         noteikt, cik salīdzinājumu tika veikts;

·         noteikt, cik apmaiņas darbību tika veikts;

·         pārtraukt algoritmu, ja dati jau ir sakārtoti.

 

Programmai jāveic šādas darbības.

1.       Jāizveido funkcija def bubble_sort(saraksts).

2.       Jānosaka saraksta garums, izmantojot len(saraksts).

3.       Jāizveido divi cikli: ārējais cikls atkārto pārbaudi, iekšējais cikls salīdzina blakus esošos elementus.

4.       Ja no diviem elementiem elements pa kreisi ir lielāks nekā elements pa labi, tie jāapmaina vietām (nedrīkst izmantot sort() vai sorted()).

5.       Jāievieš optimizācija – ja vienā pilnā ciklā nenotiek neviena apmaiņa, algoritms jāpārtrauc.

6.       Jāsaskaita un jāizvada veikto salīdzinājumu skaits.

7.       Jāsaskaita un jāizvada veikto apmaiņu skaits.

8.       Jāizvada sakārtotais saraksts.

 

Programma jāpārbauda ar šādiem piemēriem.

"""


def bubble_sort(saraksts):
    Sarakstagarums = len(saraksts)
    for i in range(Sarakstagarums):
        for j in range(0, Sarakstagarums - i - 1):
            if saraksts[j] > saraksts[j+1]:
               saraksts[j], saraksts[j+1] = saraksts[j+1], saraksts[j]

manssarakts = [9, 7, 5, 3, 1]
bubble_sort(manssarakts)
print("Skaitli: ", manssarakts)