"""Dots uzdevuma apraksts. Papildini klasi SportaInventars, lai tā varētu uzskaitīt sporta inventāra vienību skaitu.
Klases konstruktorā saglabā inventāra nosaukumu un vienību skaitu.
Izveido metodes:
• pievienot(skaits) – palielina vienību skaitu;
• izsniegt(skaits) – ja vienību pietiek, samazina skaitu; ja nepietiek, izvada “Nepietiek inventāra”;
• paradit_info() – izvada inventāra nosaukumu un pašreizējo vienību skaitu.
Izpildi doto scenāriju.

class SportaInventars:
    def __init__(self, inventara_nosaukums, daudzums):
        # papildini konstruktoru un metodes
        pass

inventars = SportaInventars("Basketbola bumbas", 20)
inventars.pievienot(4)
inventars.izsniegt(7)
inventars.paradit_info()
Ieraksti pilnu klases definīciju un dotā scenārija izpildes rezultātu.

Obligāta prasība: kodā pievieno jēgpilnus komentārus, kas paskaidro klases un metožu uzdevumu, kā arī būtisko darbību loģiku. Komentāri tiek vērtēti atsevišķi.

Atbildes teksts Jautājums 1
"""
class SportaInventars:
    def __init__(self, inventara_nosaukums, daudzums):
        # papildini konstruktoru un metodes
        self.inventara_nosaukums = inventara_nosaukums
        self.daudzums = daudzums
  
    def pievienot(self, summa):
        self.daudzums += summa
        print("Veiksmigi pievienoji:", summa)
    
    def izsniegt(self, summa):
        if self.daudzums >= summa:
            self.daudzums -= summa
            print("Izņemtas bumbas:", summa)
        else:
            print("Nepietiek Bumbas!")
    def paradit_info(self):
        print(self.inventara_nosaukums,  self.daudzums)


inventars = SportaInventars("Basketbola bumbas", 20)
inventars.pievienot(4)
inventars.izsniegt(7)
inventars.paradit_info()