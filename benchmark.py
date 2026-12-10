import signal
import math
import pandas as pd
import sys #ozyineleme siniri icin

import config
from data_generator import oge_uret
from utils import olcum_suresi, sapma_hesapla, csv_baslat, sonuc_kaydet

from algorithms.brute_force import brute_force
from algorithms.greedy import greedy
from algorithms.backtracking import backtracking
from algorithms.dp_top_down import dp_top_down
from algorithms.dp_bottom_up import dp_bottom_up

from config import (
    NESNE_SAYISI,
    KAPASITE,
    BRUTE_FORCE_NESNE_SAYISI,
    BACKTRACKING_NESNE_SAYISI,
    KUCUK_KAPASITE_CARPAN,
    MAX_BRUTE_FORCE_OGE_SAYISI,
    MAX_BACKTRACKING_OGE_SAYISI,
    VERI_TURLERI,
    TEKRAR,
    RANDOM_SEED,
    SONUC_DOSYASI,
    CSV_SUTUNLAR
)

#Deneylerde kullanilacak algoritmalar
ALGORITMALAR = {
    "Brute Force": brute_force,
    "Greedy": greedy,
    "Backtracking": backtracking,
    "DP Top-Down": dp_top_down,
    "DP Bottom-Up": dp_bottom_up
}

#Kucuk girdi deneyleri
def kucuk_deney_kosullari():
    nesne_sayilari = sorted( #kucukten buyuge siralar
        set(BRUTE_FORCE_NESNE_SAYISI + BACKTRACKING_NESNE_SAYISI) #set() ile tekrar eden nesne sayilari kaldirilir
    )

    kosullar = []

    #Brute Force ve backtracking deneylerinde kapasiteyi nesne sayisinin 10 katı olarak ayarlar
    for n in nesne_sayilari:
        kapasite = n * KUCUK_KAPASITE_CARPAN

        #Elde edilen her n ve kapasite degeri icin kosullar listesine ekler
        kosullar.append({
            "nesne_sayisi": n,
            "kapasite": kapasite
        })

    return kosullar

#Buyuk girdi deneyleri
def buyuk_deney_kosullari():
    kosullar = []

    for n in NESNE_SAYISI:
        for kapasite in KAPASITE: #Kapasitedeki her deger icin ayri ayri olusturur

            #Elde edilen her n ve kapasite degeri icin kosullar listesine ekler
            kosullar.append({
                "nesne_sayisi": n,
                "kapasite": kapasite
            })

    return kosullar

#Brute force ve backtracking icin sinirlari kontrol eder
def algoritma_uygun_mu(algoritma_adi, n):
    if algoritma_adi == "Brute Force":
        return n <= MAX_BRUTE_FORCE_OGE_SAYISI and n in BRUTE_FORCE_NESNE_SAYISI
    elif algoritma_adi == "Backtracking":
        return n <= MAX_BACKTRACKING_OGE_SAYISI and n in BACKTRACKING_NESNE_SAYISI
    return True

#Tek bir deney icin hesaplamalari yapar
def deney_calistir(n, kapasite, veri_tipi, tekrar, dosya_yolu=SONUC_DOSYASI):
    seed = RANDOM_SEED + tekrar - 1
    #Özyineleme sınırı ayarla
    sys.setrecursionlimit(max(2500, n * 10)) #girdinin buyuklugune gore ozyineleme sinirini ayarlar
    
    ogeler = oge_uret(n, veri_tipi, seed=seed)

    sonuclar = {}

    #Algoritmalari sirayla calistirir
    for algoritma_adi, algoritma in ALGORITMALAR.items():
        if not algoritma_uygun_mu(algoritma_adi, n):
            continue #uygun degilse diger algoritmayi calistirir

        #Calistigini konsola yazdirir
        print(
            f"Calisiyor: {algoritma_adi}",
            f"Nesne Sayisi(n): {n}",
            f"Kapasite(W): {kapasite}",
            f"Veri Tipi: {veri_tipi}",
            f"Tekrar: {tekrar}",
            flush=True
        )


        try:
            sonuc, sure = olcum_suresi(algoritma, ogeler.copy(), kapasite) #algoritmayi olcum suresine ekler
            
            #elde edilen sonucu sonuclar listesine ekler
            sonuclar[algoritma_adi] = {
                "sonuc": sonuc,
                "sure": sure,
                "durum": "basarili"
            }
        except (RecursionError, MemoryError) as hata:
            #Rekursiyon veya belek hatasi olusursa
            sonuclar[algoritma_adi] = {
                "sonuc": None,
                "sure": None, 
                "durum": type(hata).__name__
            }

            print(f"Hata: {hata}")

    optimum = None #optimum degeri baslangicta none olarak ayarlar

    kesin_algoritmalar = [
        "Brute Force",
        "Backtracking",
        "DP Top-Down",
        "DP Bottom-Up"
    ]

    #Optimum degeri belirle
    for ad in kesin_algoritmalar:
        if ad in sonuclar:
            if sonuclar[ad]["durum"] == "basarili":
                optimum = sonuclar[ad]["sonuc"]
                break

    #Kesin algoritmalarin sonuclarini kontrol et
    for ad in kesin_algoritmalar:
        if ad in sonuclar:
            bilgi = sonuclar[ad] #o anki algoritmayi alir
            if bilgi["durum"] == "basarili": #basarili oldugu durumlar icin
                if bilgi["sonuc"] != optimum: #optimum degeriyle uyusmazlik varsa
                    raise ValueError( #hata verir
                        f"Optimum sonuc uyusmazligi: {ad}"
                    )

    for algoritma_adi, bilgi in sonuclar.items():

        sapma = None

        if ( #Greedy algoritmasi ve optimum degeri varsa
            algoritma_adi == "Greedy"
            and optimum is not None
            and bilgi["durum"] == "basarili"
        ):

            if not 0 <= bilgi["sonuc"] <= optimum: #greedy sonucu 0 ile optimum degeri arasinda degilse

                raise ValueError( 
                    "Greedy sonucu gecersiz."
                )

            #optimal deger ile greedy arasi sapmayi hesaplar
            sapma = sapma_hesapla(
                optimum,
                bilgi["sonuc"]
            )

        #elde edilen sonucu csv kaydeder
        kayit = {
            "Algoritma": algoritma_adi,
            "Veri_Tipi": veri_tipi,
            "Oge_Sayisi": n,
            "Kapasite": kapasite,
            "Tekrar": tekrar,
            "Seed": seed,
            "Sure": bilgi["sure"],
            "Sonuc": bilgi["sonuc"],
            "Optimal_Deger": optimum,
            "Sapma_Yuzdesi": sapma,
            "Durum": bilgi["durum"]
        }

        sonuc_kaydet(
            dosya_yolu,
            CSV_SUTUNLAR,
            kayit
        )

def benchmark():

    csv_baslat(
        SONUC_DOSYASI,
        CSV_SUTUNLAR
    )

    #kucuk ve buyuk deney kosullarini birlestirir
    kosullar = (
        kucuk_deney_kosullari()
        + buyuk_deney_kosullari()
    )

    for veri_tipi in VERI_TURLERI: # veri tiplerini sirayla alir

        for kosul in kosullar: #kucuk ve buyuk deney kosullarini sirayla alir
            n = kosul["nesne_sayisi"]
            kapasite = kosul["kapasite"]

            for tekrar in range(1, TEKRAR + 1): #tekrar sayilarini sirayla alir
                #elde edilen her n ve kapasite degeri icin deney calistirir
                deney_calistir(
                    n,
                    kapasite,
                    veri_tipi,
                    tekrar
                )

    print("Butun deneyler tamamlandi.")

if __name__ == "__main__":
    benchmark()