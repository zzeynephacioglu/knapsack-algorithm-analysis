import time
import csv
from pathlib import Path

from algorithms.greedy import greedy
from algorithms.dp_bottom_up import dp_bottom_up
from utils import olcum_suresi, sapma_hesapla

KOLI_KAPASITESI = 85

#Urun kodu, urun adı, hacim(litre), satis fiyati(TL)
urunler = [
    ("U01", "Kisa kollu badi", 4, 650),
    ("U02", "Uzun kollu badi", 5, 850),
    ("U03", "Bambu badi", 4, 1100),
    ("U04", "Pamuklu badi", 5, 950),
    ("U05", "Desenli badi", 6, 1000),
    ("U06", "Askili badi", 3, 550),
    ("U07", "Yenidogan badi", 4, 800),
    ("U08", "Fermuarli tulum", 8, 1500),
    ("U09", "Citcitli tulum", 7, 1300),
    ("U10", "Bambu tulum", 6, 1600),
    ("U11", "Pamuklu tulum", 8, 1400),
    ("U12", "Desenli tulum", 7, 1200),
    ("U13", "Kislik tulum", 12, 2100),
    ("U14", "Yazlik tulum", 5, 1050),
    ("U15", "Patikli tulum", 9, 1750),
    ("U16", "Patiksiz tulum", 7, 1350),
    ("U17", "Bebek pijama takimi", 8, 1450),
    ("U18", "Bebek alt ust takim", 9, 1800),
    ("U19", "Yenidogan seti", 10, 2300),
    ("U20", "Hastane cikis seti", 14, 2800),
    ("U21", "Bebek pantolonu", 5, 750),
    ("U22", "Bebek tisortu", 4, 700),
    ("U23", "Bebek sortu", 3, 450),
    ("U24", "Bebek battaniyesi", 12, 1900),
    ("U25", "Muslin battaniye", 6, 1250),
    ("U26", "Bebek sapkasi", 2, 350),
    ("U27", "Bebek corabi", 2, 300),
    ("U28", "Bebek onlugu", 3, 500),
    ("U29", "Bebek hirkasi", 9, 1550),
    ("U30", "Bebek elbise", 8, 1400)
]

ogeler = [
    (urun[2], urun[3])
    for urun in urunler
]

#Optimum ve greedy olcum surelerini hesapla
def algoritmalari_calistir():
    dp_sonuc, dp_sure = olcum_suresi(dp_bottom_up, ogeler.copy(), KOLI_KAPASITESI)
    greedy_sonuc, greedy_sure = olcum_suresi(greedy, ogeler.copy(), KOLI_KAPASITESI)
    return greedy_sonuc, dp_sonuc, greedy_sure, dp_sure
    

#Greedy algoritmasinin sectigi urunu belirlemek icin
def greedy_urun_secimi(urunler, kapasite):

    #urunleri fiyata göre azalan şekilde sırala
    sirali_urunler = sorted(
        urunler,
        key=lambda urun: urun[3] / urun[2],
        reverse=True
    )

    secilenler = []
    kalan_kapasite = kapasite

    #en yüksek fiyata göre sıralanmış urunlerden en uygununu seç
    for urun in sirali_urunler:

        if urun[2] <= kalan_kapasite:

            secilenler.append(urun)
            kalan_kapasite -= urun[2]

    return secilenler

#DP Bottom-Up algoritmasinin sectigi urunleri belirlemek icin
def dp_urun_secimi(urunler, kapasite):

    n = len(urunler)

    #DP tablosunu olusturur
    dp = [
        [0] * (kapasite + 1)
        for _ in range(n + 1)
    ]

    #DP tablosunu doldurur
    for i in range(1, n + 1):

        hacim = urunler[i - 1][2]
        deger = urunler[i - 1][3]

        for w in range(kapasite + 1): #koli kapasitesini 1 artırarak her koli icin hesapla

            if hacim <= w: #urun hacmi koli kapasitesinden kucuk veya esitse

                dp[i][w] = max(
                    dp[i - 1][w], #urun eklenmezse
                    deger + dp[i - 1][w - hacim] #urun eklenirse
                )

            else: #urun hacmi koli kapasitesinden buyukse

                dp[i][w] = dp[i - 1][w]

    # Seçilen ürünleri bul
    secilenler = []
    w = kapasite

    for i in range(n, 0, -1): #son satirdan baslayarak geri don

        if dp[i][w] != dp[i - 1][w]: #eger bir onceki satirdan farkliysa

            urun = urunler[i - 1] #urun eklenmis demektir
            secilenler.append(urun) #urun secilenlere eklenir

            w -= urun[2] #urun hacmi koli kapasitesinden cikarilir

    secilenler.reverse() #urunler ters sirada oldugu icin duzeltilir

    return secilenler

#Secilen urunlerin bilgilerini hesaplamak icin
def toplam_hacim(secilenler):

    return sum(urun[2] for urun in secilenler)


def toplam_deger(secilenler):

    return sum(urun[3] for urun in secilenler)


#Sonuclari yazdir
def sonuclari_yazdir(algoritma, secilenler, sure):

    hacim = toplam_hacim(secilenler)
    deger = toplam_deger(secilenler)

    print("\n" + "=" * 45)
    print(algoritma)
    print("=" * 45)

    for urun in secilenler:

        print(
            f"{urun[0]} - {urun[1]} | "
            f"{urun[2]} L | {urun[3]} TL"
        )

    print("Secilen urun sayisi:", len(secilenler))
    print("Toplam hacim:", hacim, "L")
    print("Kalan kapasite:", KOLI_KAPASITESI - hacim, "L")
    print("Toplam deger:", deger, "TL")
    print(f"Calisma suresi: {sure:.8f} saniye")

#Sonuclari CSV dosyasina kaydet
def sonuclari_kaydet(sonuclar):

    dosya = Path("results/real_world_results.csv")

    dosya.parent.mkdir(parents=True, exist_ok=True) #dosya yoksa olusturur

    with open(
        dosya, "w", newline="", encoding="utf-8"
    ) as file: #dosyayi yazmak icin acar

        writer = csv.writer(file)

        writer.writerow([
            "Algoritma",
            "Urun_Sayisi",
            "Toplam_Hacim",
            "Kalan_Kapasite",
            "Toplam_Deger",
            "Sure",
            "Sapma_Yuzdesi"
        ])
        
        writer.writerows(sonuclar)

#Ana fonksiyon
def main():

    print("\nTEKSTIL FIRMASI KOLI OPTIMIZASYONU")
    print("Toplam urun paketi:", len(urunler))
    print("Koli kapasitesi:", KOLI_KAPASITESI, "L")

    #Optimum ve greedy algoritmalarini calistir
    greedy_sonuc, dp_sonuc, greedy_sure, dp_sure = (
        algoritmalari_calistir()
    )

    #Greedy algoritmasinin sectigi urunleri belirlemek icin
    greedy_urunler = greedy_urun_secimi(
        urunler, KOLI_KAPASITESI
    )

    #DP Bottom-Up algoritmasinin sectigi urunleri belirlemek icin
    dp_urunler = dp_urun_secimi(
        urunler, KOLI_KAPASITESI
    )

    # Sonuçların doğrulanması
    assert toplam_hacim(greedy_urunler) <= KOLI_KAPASITESI
    assert toplam_hacim(dp_urunler) <= KOLI_KAPASITESI

    assert toplam_deger(greedy_urunler) == greedy_sonuc
    assert toplam_deger(dp_urunler) == dp_sonuc

    assert greedy_sonuc <= dp_sonuc #greedy sonucun dp sonucundan kucuk veya esit oldugunu kontrol eder

    sonuclari_yazdir(
        "Greedy", greedy_urunler, greedy_sure
    )

    sonuclari_yazdir(
        "DP Bottom-Up", dp_urunler, dp_sure
    )

    sapma = sapma_hesapla(dp_sonuc, greedy_sonuc)

    print("\nSONUC KARSILASTIRMASI")
    print("Optimal deger:", dp_sonuc, "TL")
    print("Greedy degeri:", greedy_sonuc, "TL")
    print(f"Greedy yuzde sapmasi: %{sapma:.4f}")

    sonuclar = [
        [
            "Greedy",
            len(greedy_urunler),
            toplam_hacim(greedy_urunler),
            KOLI_KAPASITESI - toplam_hacim(greedy_urunler),
            greedy_sonuc,
            greedy_sure,
            sapma
        ],
        [
            "DP Bottom-Up",
            len(dp_urunler),
            toplam_hacim(dp_urunler),
            KOLI_KAPASITESI - toplam_hacim(dp_urunler),
            dp_sonuc,
            dp_sure,
            0.0
        ]
    ]

    sonuclari_kaydet(sonuclar)

    print("Sonuclar CSV dosyasina kaydedildi.")


if __name__ == "__main__":
    main()