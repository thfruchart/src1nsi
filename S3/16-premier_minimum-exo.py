def indice_arrêt(hauteurs):
    n = len(hauteurs)
    for i in range(n-1) :
        print(i, 't[i]',hauteurs[i], "  et t[i+1]" , hauteurs[i+1])
        if hauteurs[i] < hauteurs[i+1]:
            return i

# Tests
#hauteurs = [3, 2, 5]
#assert indice_arrêt(hauteurs) == 1

#hauteurs = [3, 5]
#assert indice_arrêt(hauteurs) == 0

#hauteurs = [10, 8, 7, 5, 5, 4, 3, 6, 6, 5, 4, 12]
#assert indice_arrêt(hauteurs) == 6
