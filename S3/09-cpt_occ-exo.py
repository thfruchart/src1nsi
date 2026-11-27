def nb_occurrences(cible, mot):
    resu = 0
    for lettre in mot : 
        if lettre == cible : 
            resu += 1
        print(lettre, cible, resu)
    return resu
# Tests
assert nb_occurrences("o", "bonjour") == 2
assert nb_occurrences("a", "abracadabra") == 5
assert nb_occurrences("i", "abracadabra") == 0
