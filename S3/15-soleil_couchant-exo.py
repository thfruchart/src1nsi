def nb_bâtiments_éclairés(hauteurs):
    h_max = 0
    nb_eclair = 0
    for h in hauteurs : 
        if h > h_max : 
            nb_eclair += 1
            h_max = h
    return nb_eclair

# Tests
assert nb_bâtiments_éclairés([2, 1, 4, 2, 0, 4, 5, 3, 5, 6]) == 4
assert nb_bâtiments_éclairés([0, 3, 1, 2]) == 1
