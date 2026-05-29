#####################################################
# ajouter des images en supprimant les commentaire 
#  ligne 11
#  ligne 134
#  utiliser ensuite la documentation pour afficher les ennemis

import pyxel
import random

pyxel.init(256, 256, title="SPACE BATTLE")
# pyxel.load('mesimages.pyxres')

jeu = {'score' : 0, 'PV' : 3, 'FINI' : False, 'niveau' : 1}
vaisseau = [60,60]
DEPLACEMENT = 2

tir_list = []
VITESSE_TIR = 4

ennemi_list = [ [240,128] ]

explose_list = []


def exploser(ennemi, tir):
    if ennemi[0] <= tir[0]+8 < ennemi[0] +16:
        if ennemi[1] <= tir[1] < ennemi[1] + 16 :
            return True
    return False

def collision(ennemi) :
    xe, ye = ennemi[0], ennemi[1]
    xv, yv = vaisseau[0], vaisseau[1]
    return  abs(xe-xv)<15 and abs(ye-yv)<15

def restart():
    jeu['score'] = 0
    jeu['PV'] = 3
    jeu['FINI'] = False
    vaisseau[0]  = 60
    vaisseau[1]  = 60
    tir_list.clear()
    ennemi_list.clear()
    
# =========================================================
# == UPDATE
# =========================================================
def update():
    """mise à jour des variables (30 fois par seconde)"""
    if pyxel.btn(pyxel.KEY_LEFT):
        vaisseau[0] -= DEPLACEMENT
    if pyxel.btn(pyxel.KEY_RIGHT):
        vaisseau[0] += DEPLACEMENT
    if pyxel.btn(pyxel.KEY_UP):
        vaisseau[1] -= DEPLACEMENT
    if pyxel.btn(pyxel.KEY_DOWN):
        vaisseau[1] += DEPLACEMENT
    
    if pyxel.btn(pyxel.KEY_R):
        restart()
    if pyxel.btn(pyxel.KEY_KP_PLUS):
        jeu['niveau'] += 1
    if pyxel.btnr(pyxel.KEY_KP_MINUS):
        if  jeu['niveau'] > 1:
            jeu['niveau'] -= 1
    
    
    # évolution des explosions
    for exp in explose_list :
        exp[2] += 1
        if exp[2] > 10 :
            explose_list.remove(exp)
        
    if jeu['FINI'] :
        return # désactive tout le reste de la mise à jour
    # TIR avec barre d'espace
    if pyxel.btnp(pyxel.KEY_SPACE, 10,10):
        tir =  [ vaisseau[0]+16 , vaisseau[1]+8 ]
        tir_list.append(tir)
    
    # animation des tirs
    for tir in tir_list : 
        tir[0] += VITESSE_TIR
    # création d'un ennemi
    if pyxel.frame_count % 5 == 0 and random.randint(0,10) < jeu['niveau'] :
        en = [256, random.randint(10,240)]
        ennemi_list.append(en)
    # déplacement des ennemis
    for ennemi in ennemi_list : 
        ennemi[0] -= 1
    # détection des tirs
    for tir in tir_list :
        for ennemi in ennemi_list :
            if exploser(ennemi,tir):
                jeu['score'] += 1
                ennemi_list.remove(ennemi)
                tir_list.remove(tir) 
                explose_list.append([ennemi[0]+8, ennemi[1]+8,1])
    # détection des collisions
    for ennemi in ennemi_list :
        if collision(ennemi):
            ennemi_list.remove(ennemi)
            explose_list.append([ennemi[0]+8, ennemi[1]+8,1])
            jeu['PV'] -= 1
            if jeu['PV'] <= 0 :
                jeu['FINI'] = True
            
    
            
        
    # suppression des valeurs inutiles
    for tir in tir_list:
        if tir[0] < 0:
            tir_list.remove(tir)
    for ennemi in ennemi_list :
        if ennemi[0] < 0 :
            ennemi_list.remove(ennemi)
            


# =========================================================
# == DRAW
# =========================================================
def draw():
    """création des objets (30 fois par seconde)"""
    # vide la fenetre
    pyxel.cls(0)
    # affichage du score
    score = "SCORE : " + str(jeu['score']) + "   PV : " + str(jeu['PV']) + "    niveau : " + str(jeu['niveau'])
    pyxel.text(5,5,score, 10)
    
    # vaisseau
    pyxel.rect(vaisseau[0], vaisseau[1],         16, 16, 12)
#    pyxel.blt(vaisseau[0], vaisseau[1], 0, 0 ,0, 16, 16, 12)
    # affichage ennemi
    for ennemi in ennemi_list : 
        pyxel.rect(ennemi[0], ennemi[1], 16, 16, 11)
    # affichage TIRS
    for tir in tir_list :
        x1, y1 = tir[0], tir[1]
        x2, y2 = x1 + 8 , y1
        col = 9
        pyxel.line(x1, y1, x2, y2, col)
    # affichage des explosions
    for exp in explose_list :
        x , y, r = exp[0], exp[1], exp[2]
        pyxel.circ(x, y, r, 10)
        for diam in range(r%3,r,3):
            pyxel.circb(x, y, diam, 9)
    # fin de partie
    if jeu['FINI'] :
        pyxel.text(5,200,"TAPER 'R' POUR REJOUER", 10)
    
    
    

pyxel.run(update, draw)
