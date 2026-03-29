import random

class Case:
    '''classe d'une case du jeu Flood.
    '''
    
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
        
        




class Modele:
    '''classe du Modele du jeu Flood.
    '''
    def __init__(self,lig=12,col=12,couleur=6):
        '''Modele , int , int, int -> None
        le constructeur du modele flood.
        '''
        self.__lig=lig
        self.__col=col
        self.__couleur=couleur
        self.__score=0
        self.__matrice=[]
         
        
        for i in range (self.__lig):
            li=[]
            for j in range (self.__col):
                num=random.randint(1,self.__couleur)
                c=Case(i,j,num,self)
                li.append(c)
                
            self.__matrice.append(li)
            
            
    def nblig(self):
        '''Modele -> int
        renvoie le nombre de ligne dans le jeu.
        '''
        return self.__lig
    
    
    def nbcol(self):
        '''Modele -> int
        renvoie le nombre de colonne dans le jeu.
        '''
        return self.__col
    
    def nb_couleurs(self):
        '''Modele -> int
        renvoie le nombre de couleur dans le jeu.
        '''
        return self.__couleur
    
    def score(self):
        '''Modele -> int
        renvoie le score actuel du joueur dans le jeu Flood.
        '''
        return self.__score
    
    def couleur(self,l:int,c:int):
        '''Modele, int, int -> int
        Renvoie la couleur de la case à la position (l, c) dans le modèle du jeu Flood.
        '''
        return self.__matrice[l][c].couleur_case()
    
    
    def choisit_couleur(self,l:int,c:int):
        '''Modele, int, int -> None
        Modifie la couleur de la case en (0, 0).
        Incrémente le score si la couleur est modifiée.
        '''
        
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
        '''Modele -> None
        Réinitialise le modèle du jeu.
        '''
       
        self.__score=0
        for i in range (self.__lig):
            for j in range (self.__col):
                num=random.randint(1,self.__couleur)
                self.__matrice[i][j]=Case(i,j,num,self)
                
                
            
    def affiche_ligne_traits(self):
        '''Modele -> None
        Affiche une ligne de traits pour séparer les lignes du plateau.
        '''
        res = "  "
        for i in range(self.__col) :
            res += "----"
        print(res)
        
    def affiche_ligne(self,lig):
        
        '''Modele, int -> None
        Affiche une ligne spécifique du plateau avec ses couleurs.
        '''
        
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
        '''Modele -> None
        Affiche le plateau de jeu complet avec ses lignes et ses colonnes.
        '''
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
        '''Modele -> str
        affiche le plateau en mode texte.
        '''
        return str(self.affiche_plateau())
    
  
    def partie_finie(self):

        for i in range(self.__lig):
            for j in range(self.__col):
                if self.__matrice[0][0].couleur_case()!=self.__matrice[i][j].couleur_case():
                    return False  

        return True

