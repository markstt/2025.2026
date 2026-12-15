""""2.. uzdevums. Lineārās meklēšanas funkcijas izveide (6 punkti)

Dots saraksts: [108, 226, 319, 407, 526]. Meklējamā vērtība: 407.

Izveido funkciju meklet(saraksts, meklejamais), kas ar for ciklu secīgi pārbauda saraksta elementus. Ja vērtība atrasta, funkcija atgriež tās indeksu; ja nav atrasta, atgriež -1.

Obligāta prasība: pievieno jēgpilnus komentārus, kas paskaidro meklēšanas darbību. Komentāri tiek vērtēti atsevišķi.

Atbildes teksts Jautājums 2
"""
def meklet(saraksts, meklejamais):
    # Pārbauda katru saraksta elementu pēc kārtas
    for indekss in range(len(saraksts)):

        # Salīdzina pašreizējo elementu ar meklējamo vērtību
        if saraksts[indekss] == meklejamais:

            # Ja vērtība atrasta, atgriež tās indeksu
            return indekss

    # Ja vērtība nav atrasta, atgriež -1
    return -1


saraksts = [108, 226, 319, 407, 526]
meklejamais = 407

rezultats = meklet(saraksts, meklejamais)

print("Meklējamā skaitļa indekss:", rezultats)