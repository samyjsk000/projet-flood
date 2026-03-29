from modele_flood import *
from vue_flood import Vue


class FloodControleur:
    '''classe du controleur du jeu Flood.
    '''
    
    def __init__(self):
        '''FloodControleur -> None
        Constructeur du controleur du jeu Flood.
        '''
        self.__modele= Modele()
        self.__vue= Vue(self)
        
    def creer_controleur_bouton(self,l:int,c:int):
        '''Floodcontroleur,int,int->func
        Crée le contrôleur pour un bouton du jeu Flood.
        '''
        def controleur_btn():
            
            
            self.__vue.redessine(l,c)
        return controleur_btn
            
    def nouvelle_partie(self):
        '''Floodcontroleur->None
        Démarre une nouvelle partie du jeu Flood.
        '''
            
        self.__vue.reinit()
            
    def demarre(self):
        '''Floodcontroleur->None
        Démarre l'interface graphique du jeu Flood.
        '''
        self.__vue.demarre()
            
            
            
            
             
