import random

#Rastgele sayı uretmek icin fonksiyon
def oge_uret(n, veri_tipi, seed=None):
    rastgele = random.Random(seed)
    ogeler = [] #Agırlık ve degerleri tutacak liste

    for _ in range(n):
        agirlik = rastgele.randint(1, 100) #1 ile 100 arasında rastgele agirlik uretmek icin

        if veri_tipi == "iliskisiz":
            deger = rastgele.randint(1, 1000) #1 ile 1000 arasi rastgele deger uretmek icin 

        elif veri_tipi == "guclu_iliskili":
            deger = agirlik + 10 #Agirlikla baglantili degisken olusturmak icin

        else:
            raise ValueError("Gecersiz veri turu") #Hata durumunda hata fırlatır

        ogeler.append((agirlik, deger)) #Uretilen agirlik ve degeri listeye eklemek icin

    return ogeler #Olusturulan oge listesini dondurur