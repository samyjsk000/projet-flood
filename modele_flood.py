import random

class Pile:
    def __init__(self):
        self.__pile = []
    
    def empiler(self,elt):
        self.__pile.append(elt)
    
    def depiler(self):
        return self.__pile.pop()

    def estVide(self):
        return len(self.__pile) == 0

class Case:
    
    def __init__(self,l,c,couleur,modele):
        
        self.__coord=(l,c)
        self.__couleur=couleur
        self.__touche=False
        self.__nblig= modele.nblig()
        self.__nbcol= modele.nbcol()
        
    def coord(self):
        return self.__coord
    
    def couleur_case(self):
        return self.__couleur
    
    def touche(self):
        return self.__touche
    
    def voisines(self):
        voisines=[]
        if self.__coord[0] ==0:
            if self.__coord[1] ==0:
                voisines.append((self.__coord[0],self.__coord[1]+1))
                voisines.append((self.__coord[0]+1,self.__coord[1]))
            elif self.__coord[1] ==self.__nbcol-1:
                voisines.append((self.__coord[0],self.__coord[1]-1))
                voisines.append((self.__coord[0]+1,self.__coord[1]))
                
            else:
                voisines.append((self.__coord[0],self.__coord[1]+1))
                voisines.append((self.__coord[0],self.__coord[1]-1))
                voisines.append((self.__coord[0]+1,self.__coord[1]))
        
                
        elif self.__coord[0] ==self.__nblig-1:
            
            if self.__coord[1] ==0:
                
                voisines.append((self.__coord[0],self.__coord[1]+1))
                voisines.append((self.__coord[0]-1,self.__coord[1]))
                
            elif self.__coord[1] ==self.__nbcol-1:
                
                voisines.append((self.__coord[0],self.__coord[1]-1))
                voisines.append((self.__coord[0]-1,self.__coord[1]))
                
            else:
                voisines.append((self.__coord[0],self.__coord[1]+1))
                voisines.append((self.__coord[0],self.__coord[1]-1))
                voisines.append((self.__coord[0]-1,self.__coord[1]))
            
                
        else:
            
            if self.__coord[1] ==0:
                
                voisines.append((self.__coord[0],self.__coord[1]+1))
                voisines.append((self.__coord[0]-1,self.__coord[1]))
                voisines.append((self.__coord[0]+1,self.__coord[1]))
                
            elif self.__coord[1] ==self.__nbcol-1:
                
                voisines.append((self.__coord[0],self.__coord[1]-1))
                voisines.append((self.__coord[0]-1,self.__coord[1]))
                voisines.append((self.__coord[0]+1,self.__coord[1]))
                
            else:
                voisines.append((self.__coord[0],self.__coord[1]+1))
                voisines.append((self.__coord[0],self.__coord[1]-1))
                voisines.append((self.__coord[0]-1,self.__coord[1]))
                voisines.append((self.__coord[0]+1,self.__coord[1]))
            
        return voisines
    
    
    def change_couleur(self,nv):
        self.__couleur=nv
            
    def change_etat(self):
        self.__touche=True
        
from copy import deepcopy

class Modele:

    def __init__(self,lig=12,col=12,couleur=6):
        self.__lig=lig
        self.__col=col
        self.__couleur=couleur
        self.__score=0
        self.__matrice=[]
        self.__pile = Pile()
        for i in range (self.__lig):
            li=[]
            for j in range (self.__col):
                num=random.randint(1,self.__couleur)
                c=Case(i,j,num,self)
                li.append(c)
            self.__matrice.append(li)
            
            
    def nblig(self):
        return self.__lig
    
    
    def nbcol(self):
        return self.__col
    
    def nb_couleurs(self):
        return self.__couleur
    
    def score(self):
        return self.__score
    
    def matrice(self):
        return self.__matrice

    def set_matrice(self,mat):
        self.__matrice = deepcopy(mat)

    def couleur(self,l:int,c:int):
        return self.__matrice[l][c].couleur_case()
    
    def set_score(self,s):
        self.__score = s

    def empiler(self,elt):
        self.__pile.empiler(elt)
    
    def depiler(self):
        return self.__pile.depiler()

    def pileVide(self):
        return self.__pile.estVide()

    def choisit_couleur(self,l:int,c:int):
        if self.__matrice[0][0].couleur_case()!=self.__matrice[l][c].couleur_case():
            self.__matrice[0][0].change_couleur(self.__matrice[l][c].couleur_case())
            self.__score+=1
    
    def voisines(self,l:int,c:int):
        return self.__matrice[l][c].voisines()
        
    def pose_couleur(self,couleur):
        if not (self.partie_finie()):
            t=self.__matrice[0][0].couleur_case()
            if t!=couleur:
                self.__matrice[0][0].change_couleur(couleur)
                self.__score+=1
                self.__matrice[0][0].change_etat()
                mat = [(0, 0)]
                while len(mat)!=0:
                    l, c = mat.pop()
                    voisines = self.voisines(l, c)
                    for i, j in voisines:
                        if self.__matrice[i][j].couleur_case() == t:
                            self.__matrice[i][j].change_couleur(couleur)
                            self.__matrice[i][j].change_etat()
                            mat.append((i, j))
                            
    
    def reinit(self):
        self.__score=0
        for i in range (self.__lig):
            for j in range (self.__col):
                num=random.randint(1,self.__couleur)
                self.__matrice[i][j]=Case(i,j,num,self)
                
            
    def affiche_ligne_traits(self):
        res = "  "
        for i in range(self.__col) :
            res += "----"
        print(res)
        
    def affiche_ligne(self,lig):
        if lig>=10:
        
            res = str(lig)+"| "
            for i in range(self.__col) :
                res += str(self.__matrice[lig][i].couleur_case())
                res += " | "
        else:
            res = str(lig)+" | "
            for i in range(self.__col) :
                res += str(self.__matrice[lig][i].couleur_case())
                res += " | "
        print(res)
        
        
    def affiche_plateau(self):
        mess= "    0 |"
        for i in range (1, self.__col):
            if i < 10:
                mess += " " + str(i)+" |"
            else:
                mess += " " +str(i)+"|"
        mess += " \n"
        print(mess)
        for i in range(self.__lig):
            self.affiche_ligne_traits()
            self.affiche_ligne(i)

        self.affiche_ligne_traits()
        
    def __str__(self):
        return str(self.affiche_plateau())
    
    def partie_finie(self):
        for i in range(self.__lig):
            for j in range(self.__col):
                if self.__matrice[0][0].couleur_case()!=self.__matrice[i][j].couleur_case():
                    return False  
        return True
    
    def approx_max_coups(self):
        nombre_essais = 30
        min_coups = float('inf')
        for _ in range(nombre_essais):
            modele_simul = deepcopy(self)
            coups = 0
            while not modele_simul.partie_finie():
                couleur = random.randint(1, self.__couleur)
                modele_simul.pose_couleur(couleur)
                coups += 1
            min_coups = min(min_coups, coups)

        return min_coups

    def meilleur_choix_coup(self):
        count_cases = {couleur: 0 for couleur in range(1, self.__couleur + 1)}
        for couleur in range(1, self.__couleur + 1):
            cases_obtenues = self.cases_obtenues_si_couleur(couleur)
            count_cases[couleur] = len(cases_obtenues)
        meilleure_couleur = max(count_cases, key=count_cases.get)
        return meilleure_couleur

    def cases_obtenues_si_couleur(self, couleur):
        cases_obtenues = set()
        couleur_reference = self.__matrice[0][0].couleur_case()
        mat = [(0, 0)]
        while len(mat) != 0:
            l, c = mat.pop()
            voisines = self.voisines(l, c)
            for i, j in voisines:
                if self.__matrice[i][j].couleur_case() == couleur_reference:
                    self.__matrice[i][j].change_couleur(couleur)
                    cases_obtenues.add((i, j))
                    mat.append((i, j))
        return cases_obtenues
    
    def get_max_coups(self):
        return self.approx_max_coups()
    
   


