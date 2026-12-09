#Buyuk girdi deney parametreleri
#Deneylerde kullanilacak nesne sayilari
NESNE_SAYISI = [100, 250, 500, 1000]

#Buyuk girdi deney parametreleri
#Canta kapsiteleri
KAPASITE = [1000, 2500, 5000, 10000]

#Deney tekrar sayisi
TEKRAR = 5

#Girdi turleri
VERI_TURLERI = ["iliskisiz", "guclu_iliskili"]

#Rastgele veri tohumu
RANDOM_SEED = 42

#Otomatik test ayarlari
TEST_SAYISI = 100
MAX_TEST_OGE_SAYISI = 20

#Kucuk girdi deney parametreleri
#================================

#Kaba kuvvet ust sinir
MAX_BRUTE_FORCE_OGE_SAYISI = 25

#Geri izleme ust sinir
MAX_BACKTRACKING_OGE_SAYISI = 50

#Brute Force icin veri boyutu
BRUTE_FORCE_NESNE_SAYISI = [5, 10, 15, 20, 25]

#Backtracking icin veri boyutu
BACKTRACKING_NESNE_SAYISI = [5, 10, 20, 30, 40, 50]

#Kapasite carpani
KUCUK_KAPASITE_CARPAN = 10

#Sonuc dosyasi
SONUC_DOSYASI = "results/benchmark_results.csv"

#CSV sutunlari
CSV_SUTUNLAR = [
    "Algoritma",
    "Veri_Tipi",
    "Oge_Sayisi",
    "Kapasite",
    "Tekrar",
    "Seed",
    "Sure",
    "Sonuc",
    "Optimal_Deger",
    "Sapma_Yuzdesi",
    "Durum"
]