def backtracking(ogeler, kapasite):
    n = len(ogeler)

    #Ogeleri orana gore siralar
    sirali_ogeler = sorted(ogeler, key=lambda x: x[1] / x[0], reverse=True) #Deger/agirlik oranina gore buyukten kucuge siralar
    en_iyi_deger = 0

    #Ust siniri hesaplar
    def ust_sinir(index, agirlik, deger):
        if index >= n: #Eger index listenin sonuna gelmisse
            return deger # Mevcut degeri dondurur

        kalan_agirlik = kapasite - agirlik #Kalan agirligi hesaplar
        ust_sinir_deger = deger #Ust sinir degerini baslangic degeriyle baslatir

        for i in range(index, n): # Liste uzerinde ilerler
            if sirali_ogeler[i][0] <= kalan_agirlik: #Eger oge sirt cantasina sigiyorsa
                kalan_agirlik -=sirali_ogeler[i][0] #Kalan agirligi gunceller
                ust_sinir_deger += sirali_ogeler[i][1] #Ust sinir degerini gunceller
            else: #Eger oge sirt cantasina sigmiyorsa
                ust_sinir_deger += sirali_ogeler[i][1] * (kalan_agirlik / sirali_ogeler[i][0]) #Ogenin degeriyle orantili olarak kalan agirligi ust sinir degerine ekler
                break
        return ust_sinir_deger #Ust sinir degerini dondurur

    #Geri izleme fonksiyonu
    def search(index, agirlik, deger):
        nonlocal en_iyi_deger #En iyi degeri dondurur

        #Kapasiteyi aşan dallari budar
        if agirlik > kapasite: #Eger agirlik kapasiteden buyukse
            return 
        if deger > en_iyi_deger: #Eger mevcut deger en iyi degerden buyukse
            en_iyi_deger = deger #En iyi degeri gunceller
        if index == n: #Eger index listenin sonuna gelmisse
            return 
        if ust_sinir(index, agirlik, deger) <= en_iyi_deger: #Eger ust sinir degeri en iyi degerden kucukse
            return  #Dali budar

        #Nesneyi alma durumu
        search(index + 1, agirlik + sirali_ogeler[index][0], deger + sirali_ogeler[index][1]) 

        #Nesneyi almama durumu
        search(index + 1, agirlik, deger)
    search(0, 0, 0) #Geri izleme baslatir
    return en_iyi_deger #En iyi degeri dondurur
