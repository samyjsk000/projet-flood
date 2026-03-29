import tkinter
from modele_flood import *


class Vue:

    def __init__(self,controleur,modele):
        self.__modele=modele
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
        self.lbl_max_coups = tkinter.Label(frameboutons, text="")
        self.lbl_max_coups.grid(row=5)
        btn_undo = tkinter.Button(frameboutons, text="Retour", command=self.__control.undo)
        btn_undo.grid(row=4)    
        self.__fenetre.bind("<Control-u>", self.__control.undo)
        self.__fenetre.bind("<Control-n>", self.__control.nouvelle_partie)

    def redessine(self, l, c, undo = False):     
        if not(self.__modele.partie_finie()):
            nv = self.__modele.couleur(l, c)
            if not undo: self.__modele.pose_couleur(nv)               
            for i in range(self.__modele.nblig()):
                for j in range(self.__modele.nbcol()):                   
                    self.__btns[i][j].config(bg=self.dict[self.__modele.couleur(i, j)]) 
            self.lbl_score.config(text="score:" + str(self.__modele.score()))
        if self.__modele.partie_finie():
            self.lbl_finie.config(text="Finie !")
            for i in range(self.__modele.nblig()):
                for j in range(self.__modele.nbcol()):
                    self.__btns[i][j].config(state='disabled')
  
    def demarre(self):
        if not self.__modele.partie_finie():
            self.__fenetre.mainloop()
        
    def reinit(self):
        self.lbl_score.config(text="score :" )
        self.lbl_finie.config(text="")
        self.__modele.reinit()
        for i in range(self.__modele.nblig()):
            for j in range(self.__modele.nbcol()):
                
                self.__btns[i][j].config(bg=self.dict[self.__modele.couleur(i,j)],state='normal')
                
    def affiche_max_coups(self, max_coups):
        self.lbl_max_coups.config(text="Coup max: " + str(max_coups))
        
    def actualise_score(self, score, max_coups):
        if score > max_coups:
            self.lbl_score.config(text="score: " + str(score), fg="red")
        else:
            self.lbl_score.config(text="score: " + str(score), fg="green")
        
    def desactiver_case(self, l, c):
        self.__btns[l][c].config(state='disabled')

    def affiche_fin_partie(self):
        self.lbl_finie.config(text="Finie !")
        self.lbl_score.config(fg='red')
        
