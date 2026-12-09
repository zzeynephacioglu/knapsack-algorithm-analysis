import time
import csv

from pathlib import Path

#Algoritmanin calisma suresini olcmek icin
def olcum_suresi(algoritma, ogeler, kapasite):
    baslangıc = time.perf_counter() #Algoritmanin baslangic zamani
    sonuc = algoritma(ogeler, kapasite) #Algoritmanin buldugu toplam deger
    bitis = time.perf_counter() #Algoritmanin bitis zamani
    return sonuc, bitis-baslangıc #Algoritmanin buldugu toplam deger ve bitis-baslangic suresini dondurur

#Greedy cozumunun optimumdan yuzde sapmasini hesaplamak icin
def sapma_hesapla(optimal, greedy_sonuc):
    if optimal == 0: #Sifira bolme hatasi almamak icin
        return 0.0

    return ((optimal - greedy_sonuc) / optimal) * 100 #Optimal ve greedy cozumleri arasindaki yuzde sapmayi hesaplar

#CSV dosyalarini olusturmak icin
def csv_baslat(dosya_yolu, sutunlar):
    #Dizin yoksa olustur
    Path(dosya_yolu).parent.mkdir(parents=True, exist_ok=True) #Path.parent dizini, parents=True tum ust dizinleri olusturur, exist_ok=True dizin zaten varsa hata vermez

    with open(dosya_yolu, 'w', newline='', encoding='utf-8') as dosya:
        yazar = csv.DictWriter(dosya, fieldnames=sutunlar) #DictWriter sozlukleri CSV formatina cevirmek icin kullanilir
        yazar.writeheader() #Sutun isimlerini yazdirir

#Deney sonucunu CSV dosyasina ekler
def sonuc_kaydet(dosya_yolu, sutunlar, sonuc):
    with open(dosya_yolu, 'a', newline='', encoding='utf-8') as dosya:
        yazar = csv.DictWriter(dosya, fieldnames=sutunlar) #DictWriter sozlukleri CSV formatina cevirmek icin kullanilir
        yazar.writerow(sonuc) #Sonucu CSV dosyasiina ekler