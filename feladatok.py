import random

""" 1. Generálj 10 dbvéletlen számot 20 és 100 között! A generált számokat írd ki a képernyőre """

def veletlen_szam():
    i=1
    """ Ez a ciklus 10x fog lefutni """
    while (i<=10):
        """ 0-t le generálja de az 1-et nem balról nyitott, jobbról zárt """
        #vel = random.random()*81+20 # 0 és 1 között generál számokat
        vel=random.randint(20,100)
        
        print(vel)
        i+=1
    print(i)

#veletlen_szam()

""" Generálj 20 db érme dobást, írd ki egymás mellé az értékét """

def erme_dobas():
    i=0
    fejdb=0
    irasdb=0
    while (i<20):
        dobas=random.randint(0,1)
        if dobas==0:
            print("Fej", end=(", "))
            fejdb+=1
        else:
            print("Írás", end=(", "))
            irasdb+=1
        i+=1
    print("", end="\n")
    print(F"Fejek száma: {fejdb}")
    print(F"Írás száma: {irasdb}")
    
#erme_dobas()


""" 
Téli napi hőmérséklet adatokat generálj. 88 nap van,
-60-tól 15-ig, hany napon volt fagypont felett hőmérséklet?
Mekkora volt az átlagos hőmérséklet?
Melyik volt az a nap, amikor a legnagyobb volt a hőingás? 
"""

def teli_hom():
    i=0
    ossz=0
    fagypont_felett_db=0
    vhom=0
    elozo_hom=0
    kulonbseg=0
    max_kulnbseg=0
    while(i<88):
        elozo_hom=vhom
        vhom=random.randint(-60,15)
        
        k_akt=abs(vhom-elozo_hom)
        if k_akt > max_kulnbseg:
            max_kulnbseg=k_akt

        print(vhom, end=(", "))
        if (vhom > 0):
            fagypont_felett_db+=1
        i+=1
        ossz+=vhom # mindig hozzáadjuk az aktuális osszeghez az újonnan generált hőt



    print("", end="\n")
    print(F"Fagypont feletti napok száma: {fagypont_felett_db}")
    print(F"Átlaghőmérséklet: {ossz/88}")
    print(F"A legnagyobb eltérés: {max_kulnbseg}")

teli_hom()