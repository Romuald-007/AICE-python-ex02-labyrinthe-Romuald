from collections import deque
def solution(labyrinthe):
    ligne= len(labyrinthe)
    colonne= len(labyrinthe[0])
    for i in range(ligne):# Repérage de la position de début et de fin
        for j in range(colonne):
            if labyrinthe[i][j]=="S":
                depart=(i,j)
            if labyrinthe[i][j]=="D":
                arriver=(i,j)   
    chemin_f=deque([[depart]])
    v={depart}
    deplacement=[(1,0),(0,1),(-1,0),(0,-1)]
    while chemin_f:
        chemin=chemin_f.popleft() # Supprime le premier élément de la liste deque et laisse un à chaque fois
        pos_lig,pos_col=chemin[-1]
        if (pos_lig,pos_col)==arriver: # Vérification de l'arrivage
            return chemin 
        else:
            for i,j in deplacement: 
                nv_lig,nv_col=pos_lig+i,pos_col+j # Définis les nouvelle position possible
                if 0<=nv_lig <ligne and  0<=nv_col<colonne : # Vérifie la position valide
                    if labyrinthe[nv_lig][nv_col] !=1 and (nv_lig,nv_col) not in v: # Véfifie les contraintes sur une position avant l'ajout
                        v.add((nv_lig,nv_col)) # Ajout de la position valide
                        chemin_f.append(chemin +[(nv_lig,nv_col)])  # Mise à jour du chemin final
    return   None
labyrinthe=[['S',0,1,0,0],[0,0,1,0,1],[1,0,0,0,'D']]
labyrinthe1=[['S',1,'D']]  
labyrinthe2=[['S',0,'D']]
labyrinthe3=[['S',0],[0,'D']]
print(solution(labyrinthe))
print(solution(labyrinthe1))
print(solution(labyrinthe2))
print(solution(labyrinthe3))