from modele_flood import *
from vue_flood import Vue
from copy import deepcopy

class FloodControleur:

    def __init__(self):
        self.__modele= Modele()
        self.__vue= Vue(self,self.__modele)
        
    def creer_controleur_bouton(self, l: int, c: int):
        def controleur_btn():
            self.__modele.empiler(deepcopy(self.__modele.matrice()))
            self.__vue.redessine(l, c)
        return controleur_btn
            
    def nouvelle_partie(self,event= None):
        max_coups = self.get_max_coups()
        self.__vue.affiche_max_coups(max_coups)
        self.__modele.reinit()
        self.__vue.reinit()
            
    def demarre(self):
        self.__vue.demarre()
        
    def get_max_coups(self):
        return self.__modele.approx_max_coups()
    
    def demarre(self):
        max_coups = self.get_max_coups()
        self.__vue.affiche_max_coups(max_coups)
        self.__vue.demarre()
        
    def verifier_fin_partie(self):
        if self.__modele.score() >= self.__modele.approx_max_coups():
            self.__vue.affiche_fin_partie()
            for i in range(self.__modele.nblig()):
                for j in range(self.__modele.nbcol()):
                    self.__vue.desactiver_case(i, j)
            
    def undo(self,event= None):
        if (not self.__modele.pileVide()):
            mat = self.__modele.depiler()
            self.__modele.set_matrice(mat)
            self.__modele.set_score(self.__modele.score() - 1)
            self.__vue.redessine(0,0,True)
            
            
             
