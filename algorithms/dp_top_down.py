from functools import lru_cache #Bellek eklemek icin kullanilir
import sys #Ozyineleme limitini arttirmak icin

sys.setrecursionlimit(5000) #Ozyineleme limitini 5000'e cektik (Proje buyuk veri deneylerinde kullanilacagi icin)

def dp_top_down(ogeler, kapasite):
    n = len(ogeler)

    @lru_cache(maxsize=None) #Bellek eklemek icin
    
    #Arama fonksiyonu
    def search(index, kalan_kapasite):
        if index == n or kalan_kapasite == 0: #Bitis kosulu
            return 0
        agirlik, deger = ogeler[index] #Agirlik ve degerin o anki indis degerini aliyoruz 

        if agirlik> kalan_kapasite: #Agirlik kapasiteden buyukse elemani alamazsin
            return search(index + 1, kalan_kapasite)
        return max(deger + search(index + 1, kalan_kapasite - agirlik), search(index + 1, kalan_kapasite)) #Elemani alirsak veya almazsak en iyi degeri dondur
    return search(0, kapasite)

    