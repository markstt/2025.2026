""""2.. uzdevums. Lineārās meklēšanas funkcijas izveide (6 punkti)

Dots saraksts: [108, 226, 319, 407, 526]. Meklējamā vērtība: 407.

Izveido funkciju meklet(saraksts, meklejamais), kas ar for ciklu secīgi pārbauda saraksta elementus. Ja vērtība atrasta, funkcija atgriež tās indeksu; ja nav atrasta, atgriež -1.

Obligāta prasība: pievieno jēgpilnus komentārus, kas paskaidro meklēšanas darbību. Komentāri tiek vērtēti atsevišķi.

Atbildes teksts Jautājums 2
"""
def meklet(saraksts, meklejamais):
    Sarakstagarums = len(saraksts)
    for i in range(Sarakstagarums):
        for j in range(0, Sarakstagarums - i - 1):
            if saraksts[j] > saraksts[j+1]:
               saraksts[j], saraksts[j+1] = saraksts[j+1], saraksts[j]
    pass

saraksts = [108, 226, 319, 407, 526]
meklet(saraksts)
print("Skaitli: ", saraksts)