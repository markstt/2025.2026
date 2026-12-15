"""1. uzdevums. Bibliotēkas grāmatu krājums (7 punkti)

Dots uzdevuma apraksts. Papildini klasi GramatuNoliktava, lai tā varētu uzskaitīt vienas grāmatas eksemplāru skaitu.
Klases konstruktorā saglabā grāmatas nosaukumu un eksemplāru skaitu.
Izveido metodes:
• pievienot(skaits) – palielina eksemplāru skaitu;
• izsniegt(skaits) – ja eksemplāru pietiek, samazina skaitu; ja nepietiek, izvada “Nepietiek eksemplāru”;
• paradit_info() – izvada grāmatas nosaukumu un pašreizējo eksemplāru skaitu.
Izpildi doto scenāriju.

class GramatuNoliktava:
    def __init__(self, nosaukums, daudzums):
        # papildini konstruktoru un metodes
        pass

gramatas = GramatuNoliktava("Python pamati", 12)
gramatas.pievienot(3)
gramatas.izsniegt(5)
gramatas.paradit_info()
Ieraksti pilnu klases definīciju un dotā scenārija izpildes rezultātu.

Obligāta prasība: kodā pievieno jēgpilnus komentārus, kas paskaidro klases un metožu uzdevumu, kā arī būtisko darbību loģiku. Komentāri tiek vērtēti atsevišķi.

Atbildes teksts Jautājums 1

"""
class GramatuNoliktava:
    def __init__(self, nosaukums, daudzums):
        # papildini konstruktoru un metodes
        self.nosaukums = nosaukums#Dodam šim mainigajiem  nosaukumus
        self.daudzums = daudzums
          # Metode palielina grāmatu eksemplāru skaitu
    def pievienot(self, summa):# Funkcijas gramatu pievenošana
        self.daudzums += summa# te daudzums + summa
        print("Veiksmigi pievienoji:", summa)#te cik gramatu tika pievienot
      # Metode izsniedz grāmatas, ja to pietiek
    def izsniegt(self, summa):
        if self.daudzums >= summa:
            self.daudzums -= summa
            print("Izņemtas Gramatas:", summa)
        else:
            print("Nepietiek Gramatas!")
             # Metode parāda grāmatas nosaukumu un pašreizējo daudzumu
    def paradit_info(self):
        print(self.nosaukums,  self.daudzums)

        pass
# Izveidojam grāmatu noliktavas objektu
gramatas = GramatuNoliktava("Python pamati", 12)
gramatas.pievienot(3)

gramatas.izsniegt(5)
gramatas.paradit_info()
#ieskaite