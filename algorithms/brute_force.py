def brute_force(ogeler, kapasite):
    #Arama fonksiyonu
    def search(index, toplam_agirlik, toplam_deger):
        #Butun nesneleri inceledik mi kontrol etmek icin
        if index == len(ogeler): #Liste sonuna geldik mi
            if toplam_agirlik <= kapasite: #Agirlik limitini astık mı
                return toplam_deger
            else:
                return 0
        else: #Buyuk olan degeri dondurmek icin
            include = search(index + 1, toplam_agirlik + ogeler[index][0], toplam_deger + ogeler[index][1]) #Agirligi ekle
            exclude = search(index + 1, toplam_agirlik, toplam_deger) #Agirligi ekleme
            return max(include, exclude) #Buyuk olan degeri dondur
    return search(0,0,0)
    
        