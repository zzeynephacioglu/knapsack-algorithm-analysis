import unittest
from benchmark import benchmark
from real_world_problem import main as gercek_hayat_calistir

#testleri calistirir
def testleri_calistir():
    print("\n--- Otomatik Dogrulama Testleri Baslatiliyor ---")
    yukleyici = unittest.TestLoader() #unittest modülünden test yükleyicisini çağırır
    paket = yukleyici.discover(start_dir="tests", pattern="test_*.py") #test klasöründeki testleri bulur
    calistirici = unittest.TextTestRunner(verbosity=2) #testleri çalıştırır
    sonuc = calistirici.run(paket) #testleri çalıştırır ve sonuçlarını döndürür
    if not sonuc.wasSuccessful(): #testler başarısızsa
        print("Bazi testler basarisiz oldu!") #hata mesajı yazdırır

#menu fonksiyonu
def menu():
    while True:
        print("\n=========================================")
        print("   0/1 SIRT CANTASI (KNAPSACK) PROJESI   ")
        print("=========================================")
        print("1 - Dogrulama Testlerini Calistir (unittest)")
        print("2 - Deneysel Olcumleri Calistir (benchmark.py)")
        print("3 - Gercek Hayat Uygulamasini Coz (real_world_problem.py)")
        print("4 - Hepsini Sirayla Calistir")
        print("0 - Cikis")

        secim = input("Seciminiz (0-4): ").strip()

        if secim == "1":
            testleri_calistir()
        elif secim == "2":
            benchmark()
        elif secim == "3":
            gercek_hayat_calistir()
        elif secim == "4":
            testleri_calistir()
            benchmark()
            gercek_hayat_calistir()
        elif secim == "0":
            print("Programdan cikiliyor...")
            break
        else:
            print("Gecersiz secim! Lutfen 0 ile 4 arasinda bir deger girin.")


if __name__ == "__main__":
    menu()