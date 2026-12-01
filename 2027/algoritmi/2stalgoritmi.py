"""Papildini funkciju linear_search(saraksts, x) tā, lai tā neatgrieztu tikai pirmā atrastā ieraksta indeksu, bet atgrieztu visu to ierakstu indeksu sarakstu, kuros atrodas meklējamā vērtība!

Nosacījumi:

Jāizmanto funkcija linear_search(saraksts, x).

Meklēšana jāveic secīgi no saraksta sākuma līdz beigām.

Jāatrod visas meklējamās vērtības sakritības, nevis tikai pirmā.

Jāizveido saraksts, kurā tiek saglabāti visi atrasto elementu indeksi.

Funkcijai jāatgriež atrasto indeksu saraksts.

Ja meklējamā vērtība nav atrasta, jāatgriež tukšs saraksts [].

Jāizvada veikto salīdzinājumu skaits.

Nav atļauts izmantot Python iebūvētās meklēšanas iespējas (in, index() u. c.).

Piemērs

Dots saraksts:

skoleni = ["Anna", "Jānis", "Anna", "Laura", "Anna"]
 
Meklējamais vārds: "Anna"

Sagaidāmais rezultāts:

Atrasto skolēnu pozīcijas: [0, 2, 4]
Salīdzinājumu skaits: 5"""

def linear_search(saraksts, x):
    salidzinajums = 0
    atrastie_indeksi = []

    for i in range(len(saraksts)):
        salidzinajums += 1

        if saraksts[i] == x:
           atrastie_indeksi.append(i)

    return atrastie_indeksi,salidzinajums

        
    
skoleni = ["Anna", "Jānis", "Anna", "Laura", "Anna"]

rezultats,salidzinajums = linear_search(skoleni , "Anna")

if len(rezultats) > 0:
    print(f"Atrasto skolēnu pozīcijas: {rezultats}")
else:
    print("Nav atrasts")

print(f"Salīdzinājumu skaits: {salidzinajums}")

