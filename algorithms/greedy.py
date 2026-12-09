def greedy(ogeler, kapasite):
    n = len(ogeler)
    
    # Ogeleri orana göre sırala
    #Ogenin degerini agırliga boler ve buyukten kucuge siralar
    sirali_ogeler = sorted(range(n), key=lambda i: ogeler[i][1] / ogeler[i][0], reverse=True)


    toplam_agirlik = 0 #Toplam agirligi tutar
    toplam_deger = 0 #Toplam degeri tutar
    sirt_cantasi = [] #Sirt cantasindaki ogeleri tutar

    #Orana gore en iyi ogeleri siralar ve ekler
    for i in sirali_ogeler:
        if toplam_agirlik + ogeler[i][0] <= kapasite: #Agirlik limitini astık mı
            toplam_agirlik += ogeler[i][0] #Agirligi ekle
            toplam_deger += ogeler[i][1] #Degeri ekle
            sirt_cantasi.append(i) #Ogeyi cantayaekle

    return toplam_deger