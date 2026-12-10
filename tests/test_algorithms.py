#Algortma doğrulama testleri
import unittest
import random

from algorithms.brute_force import brute_force
from algorithms.greedy import greedy
from algorithms.backtracking import backtracking
from algorithms.dp_top_down import dp_top_down
from algorithms.dp_bottom_up import dp_bottom_up

from tests.test_cases import TEST_CASES
from data_generator import oge_uret

from config import MAX_TEST_OGE_SAYISI, TEST_SAYISI, RANDOM_SEED


#Python'un hazir dogrulama fonksiyonunu kullanmak icin unittest.TestCase'de kalıtım aldık 
class TestAlgoritmalar(unittest.TestCase):
    def test_et(self):
        for case in TEST_CASES: #Yedi test ornegini sirayla al
            with self.subTest(name=case["name"]): #her test ornegine isim ver
                ogeler = case["items"] #Test orneginden oge listesini al
                kapasite = case["capacity"] #Test orneginden kapasiteyi al
                beklenen_deger = case["expected"] #Test orneginden beklenen degeri al

                #Her algoritmayi test et
                bf = brute_force(ogeler.copy(), kapasite) 
                gr = greedy(ogeler.copy(), kapasite)
                bt = backtracking(ogeler.copy(), kapasite)
                td = dp_top_down(ogeler.copy(), kapasite)
                bu = dp_bottom_up(ogeler.copy(), kapasite)

                #Dort algoritma da optimum cozumu garanti ettigi icin beklenen degere esit olmali
                self.assertEqual(bf, beklenen_deger)
                self.assertEqual(bt, beklenen_deger)
                self.assertEqual(td, beklenen_deger)
                self.assertEqual(bu, beklenen_deger)   
                
                #Greedy algoritmasi optimum degeri garanti etmez ama 0'dan buyuk ve optimumden kucuk veya esit olmali
                self.assertGreaterEqual(gr, 0)
                self.assertLessEqual(gr, beklenen_deger)


    #Greedy algoritmasinin optimum degeri bulamadigini gosteren ornek test metodu
    def test_greedy_karsi_ornek(self):
        ogeler = [
            (10, 60),
            (20, 100),
            (30, 120)
        ]
        kapasite = 50

        optimum = brute_force(ogeler.copy(), kapasite) #En iyi degeri bul
        greedy_sonuc = greedy(ogeler.copy(), kapasite) #Greedy algoritmasini calistir

        self.assertEqual(optimum, 220) #En iyi deger 220 mi
        self.assertEqual(greedy_sonuc, 160) #Greedy algoritmasinin sonucu 160 mi

        self.assertLess(greedy_sonuc, optimum) #Greedy algoritmasinin sonucu optimumden kucuk mu
    

    #Rastgele uretilen 100 veri kumesi ile algoritmalarin dogrulugunu test eder
    def test_rastgele_uret(self):
        #Rastgele sayi uretici
        rng = random.Random(RANDOM_SEED) #Testlerin tekrarlanabilir olmasini saglar

        for i in range(TEST_SAYISI):
            n = rng.randint(1, MAX_TEST_OGE_SAYISI) #Rastgele oge sayisi
            kapasite = rng.randint(1, 500) #Rastgele kapasite belirlenir

            #50 iliskisiz ve 50 guclu iliskili veri kumesi olusturulur
            if i % 2 == 0:
                veri_tipi = "iliskisiz"
            else:
                veri_tipi = "guclu_iliskili"
            
            #Veri kumesi olusturulur
            ogeler = oge_uret(n, veri_tipi, seed=RANDOM_SEED + i)

            #Her veri kumesi ayri bir test olarak degerlendirilir
            with self.subTest(
                test=i + 1,
                n=n,
                capacity=kapasite,
                data_type=veri_tipi
            ):

                ##Brute force ile optimum sonuc bulunur
                optimum = brute_force(ogeler.copy(), kapasite) 

                #Diger algoritmalarin sonuclari hesaplanir
                gr = greedy(ogeler.copy(), kapasite)
                bt = backtracking(ogeler.copy(), kapasite)
                td = dp_top_down(ogeler.copy(), kapasite)
                bu = dp_bottom_up(ogeler.copy(), kapasite)

                #Dort algoritma da optimum cozumu garanti ettigi icin beklenen degere esit olmali
                self.assertEqual(bt, optimum)
                self.assertEqual(td, optimum)
                self.assertEqual(bu, optimum)   
                
                #Greedy algoritmasinin gecerli deger araliginda oldugu kontrol edilir
                self.assertGreaterEqual(gr, 0) #Negatif sonuc uretilmemesi
                self.assertLessEqual(gr, optimum) #Optimum degerin asilmamasi


    #Data generator dosyasının dogru calisip calismadigini test etmek icin
    def test_data_generator(self):

        #Farkli veri tipleri test edilir
        for veri_tipi in [
            "iliskisiz",
            "guclu_iliskili"
        ]:

            #Her veri tipi ayri bir test olarak degerlendirilir
            with self.subTest(veri_tipi=veri_tipi):

                ogeler = oge_uret( #20 oge ile veri kumesi olusturulur
                    20,
                    veri_tipi,
                    seed=RANDOM_SEED
                )

                self.assertEqual(len(ogeler), 20) #20 oge olusturuldu mu

                for agirlik, deger in ogeler: #Her oge icin
                    self.assertGreaterEqual(agirlik, 1) #Agirlik 1'den buyuk veya esit mi
                    self.assertLessEqual(agirlik, 100) #Agirlik 100'den kucuk veya esit mi

                    if veri_tipi == "iliskisiz": 
                        self.assertGreaterEqual(deger, 1) #Deger 1'den buyuk veya esit mi
                        self.assertLessEqual(deger, 1000) #Deger 1000'den kucuk veya esit mi

                    else:
                        self.assertEqual( #Deger agirligin 10 fazlasi mi
                            deger, 
                            agirlik + 10
                        )

if __name__ == '__main__': #Testleri calistir
    unittest.main()


