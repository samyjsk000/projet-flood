import tkinter
from modele_flood import *


class Vue:
    '''classe de la vu du jeu Flood avec tkinter.
    '''
    def __init__(self,controleur):
        '''Vue, FloodControleur -> None
        Constructeur de la vue du jeu Flood.
        '''
        
        self.__modele=Modele()
        self.__control=controleur
        self.__fenetre =tkinter.Tk()
        self.__fenetre.title("Flood Game")
        
        
        framegame = tkinter.Frame(self.__fenetre)
        framegame.pack(side='left')
        
        frameboutons = tkinter.Frame(self.__fenetre)
        frameboutons.pack(side='right')
        
        self.dict={1:"red" , 2:"green", 3:"blue", 4:"purple" , 5:"orange", 6:"yellow"}
        
        
        self.__btns = list()
        for i in range(self.__modele.nblig()):
            li=[]
            for j in range(self.__modele.nbcol()):
                
                btn= tkinter.Button(framegame, bg=self.dict[self.__modele.couleur(i,j)],command=self.__control.creer_controleur_bouton(i,j), width=4, height=2)
                li.append(btn)
                btn.grid(row=i, column=j)
                
            self.__btns.append(li)
            
        self.lbl_finie = tkinter.Label(frameboutons, text="")
        self.lbl_finie.grid(row=0)
        
        self.lbl_score = tkinter.Label(frameboutons, text="score:")
        self.lbl_score.grid(row=1)
        btn_recom = tkinter.Button(frameboutons, text="Recommencer", command=self.__control.nouvelle_partie)
        btn_recom.grid(row=2)

        btn_quitter = tkinter.Button(frameboutons, text="Au revoir", command=self.__fenetre.destroy)
        btn_quitter.grid(row=3)
        

    
    def redessine(self, l, c):
        '''Vue,int,int->None
        Redessine la vue après avoir cliqué sur la bouton (l, c).
        '''
        if not(self.__modele.partie_finie()):
            nv = self.__modele.couleur(l, c)
            self.__modele.pose_couleur(nv)
               
            for i in range(self.__modele.nblig()):
                for j in range(self.__modele.nbcol()):
                    
                    self.__btns[i][j].config(bg=self.dict[self.__modele.couleur(i, j)])
                
            self.lbl_score.config(text="score:" + str(self.__modele.score()))

        if self.__modele.partie_finie():
            self.lbl_finie.config(text="Finie!")
            for i in range(self.__modele.nblig()):
                for j in range(self.__modele.nbcol()):
                    self.__btns[i][j].config(state='disabled')

                
         
    def demarre(self):
        '''Vue -> None
        Démarre l'interface graphique du jeu Flood.
        '''
        if not self.__modele.partie_finie():
            self.__fenetre.mainloop()
        
    def reinit(self):
        '''Vue -> None.
        Réinitialise la vue et le modèle du jeu Flood.
        '''
        self.lbl_score.config(text="score:" )
        self.lbl_finie.config(text="")
        self.__modele.reinit()
        for i in range(self.__modele.nblig()):
            for j in range(self.__modele.nbcol()):
                
                self.__btns[i][j].config(bg=self.dict[self.__modele.couleur(i,j)],state='normal')
        
        
        
        
        

