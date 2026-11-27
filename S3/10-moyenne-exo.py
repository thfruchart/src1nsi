def moyenne(valeurs):
    effectif = 0
    somme_valeurs = 0
    for x in valeurs:
        somme_valeurs += x
        effectif += 1
    return somme_valeurs / effectif
# Tests
def sont_proches(x, y):
    return abs(x - y) < 10**-6

assert sont_proches(moyenne([10, 20, 30, 40, 60, 110]), 45.0)
assert sont_proches(moyenne([1, 3]), 2.0)
assert sont_proches(moyenne([44, 51, 12, 72, 65, 34]), 139 / 3)
