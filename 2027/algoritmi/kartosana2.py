
def bubble_sort(saraksts):
    sarakstsGarums = len(saraksts)
    salidzinajumi = 0
    apmainas = 0

    for sarakstaelements in range(sarakstsGarums):
        notikaApmaina = False

        for salidzinamaisElements in range(sarakstsGarums - sarakstaelements - 1):
            salidzinajumi += 1

            if saraksts[salidzinamaisElements] > saraksts[salidzinamaisElements + 1]:
                saraksts[salidzinamaisElements], saraksts[salidzinamaisElements + 1] = saraksts[salidzinamaisElements + 1], saraksts[salidzinamaisElements]

                apmainas += 1
                notikaApmaina = True

        if not notikaApmaina:
            break

    print("Sakartotais rezultats:", saraksts)
    print("Salidzinajumi:", salidzinajumi)
    print("Apmainas:", apmainas)


points = [78, 45, 92, 60, 85]
bubble_sort(points)

parbaudes = [
    [],
    [1],
    [5, 5, 5],
    [1, 2, 3, 4],
    [9, 7, 5, 3, 1]
]

for saraksts in parbaudes:
    bubble_sort(saraksts)
