

def linear_search(saraksts, x):
    salidzinajums = 0
    for i in range(len(saraksts)):
        salidzinajums += 1

        if saraksts[i] == x:
            return i, salidzinajums

        
    return -1, salidzinajums
saraksts = ["Anna", "Jānis", "Laura", "Mārtiņš"]

rezultats,salidzinajums = linear_search(saraksts , "Anna")

if rezultats != -1:
    print(f"Skolnieks tika atrasts : {saraksts[rezultats]}")
    print(f"Indeks : {rezultats}")
    print(f"Salidzinjaumu skaits: {salidzinajums}")
else:
    print("Nav atrasts")

rezultats,salidzinajums = linear_search(saraksts , "Laura")

if rezultats != -1:
    print(f"Skolnieks tika atrasts : {saraksts[rezultats]}")
    print(f"Indeks : {rezultats}")
    print(f"Salidzinjaumu skaits: {salidzinajums}")
else:
    print("Nav atrasts")
rezultats,salidzinajums = linear_search(saraksts , "Mārtiņš")

if rezultats != -1:
    print(f"Skolnieks tika atrasts : {saraksts[rezultats]}")
    print(f"Indeks : {rezultats}")
    print(f"Salidzinjaumu skaits: {salidzinajums}")
else:
    print("Nav atrasts")
rezultats,salidzinajums = linear_search(saraksts , "Janis")

if rezultats != -1:
    print(f"Skolnieks tika atrasts : {saraksts[rezultats]}")
    print(f"Indeks : {rezultats}")
    print(f"Salidzinjaumu skaits: {salidzinajums}")
else:
    print("Nav atrasts")
