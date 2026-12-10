import unittest

from utils import olcum_suresi, sapma_hesapla
from algorithms.brute_force import brute_force

import csv
import tempfile

from pathlib import Path

from config import CSV_SUTUNLAR
from utils import csv_baslat, sonuc_kaydet


class TestUtils(unittest.TestCase):

    # Sure olcum fonksiyonunu test eder
    def test_olcum_suresi(self):

        ogeler = [(10, 60), (20, 100), (30, 120)]
        kapasite = 50

        #sure olcumu yapar
        sonuc, sure = olcum_suresi(
            brute_force,
            ogeler.copy(),
            kapasite
        )

        self.assertEqual(sonuc, 220) # brute force sonucu 220 olmalidir
        self.assertGreaterEqual(sure, 0) # sure 0'dan buyuk veya esit olmalidir


    # sapma_hesapla fonksiyonunu test eder
    def test_sapma_hesapla(self):

        #referans deger ve elde edilen deger icin sapmayi dogrular
        self.assertAlmostEqual(
            sapma_hesapla(220, 160),
            27.272727,
            places=5
        )

        #esit degerlerde yuzde sapmasinin 0 oldugu durumu dogrular
        self.assertEqual(
            sapma_hesapla(220, 220), 0.0
        )

        #sifir deger girildiginde 0 dondugunu test eder
        self.assertEqual(
            sapma_hesapla(0, 0), 0.0
        )

    #CSV baslatma ve sonuc kaydetme fonksiyonlarini test eder    
    def test_csv_operations(self):

        #gecici dizin olusturur
        with tempfile.TemporaryDirectory() as temp:

            file_path = Path(temp) / "test_results.csv" #gecici dizin icindeki dosynin yolunu belirler

            #csv dosyasini baslatir
            csv_baslat(
                file_path,
                CSV_SUTUNLAR
            )

            #kaydedilecek ornek dosyayi tanimlar
            result = {
                "Algoritma": "greedy",
                "Veri_Tipi": "iliskisiz",
                "Oge_Sayisi": 10,
                "Kapasite": 50,
                "Tekrar": 1,
                "Seed": 42,
                "Sure": 0.001,
                "Sonuc": 160,
                "Optimal_Deger": 220,
                "Sapma_Yuzdesi": 27.27,
                "Durum": "ok"
            }

            #olusturulan sonucu csv dosyasina kaydeder
            sonuc_kaydet( 
                file_path,
                CSV_SUTUNLAR,
                result
            )

            self.assertTrue(file_path.exists()) #csv dosyasinin diskte oldugunu dogrular

            #dosyayi açip satirlari okur
            with open(
                file_path,
                newline="",
                encoding="utf-8"
            ) as file:

                reader = csv.DictReader(file)
                rows = list(reader)

                #csv basliklarinin sutunlarla eslestigini kontrol eder
                self.assertEqual(
                    reader.fieldnames,
                    CSV_SUTUNLAR
                )

            self.assertEqual(len(rows), 1) #sadece 1 sonucun oldugunu dogrular

            #ilk satirdaki algoritma alaninin dogru oldugunu kontrol eder
            self.assertEqual(
                rows[0]["Algoritma"],
                "greedy"
            )

            #ilk satirdaki sonuc alaninin tamsayi olarak dogru oldugunu kontrol eder
            self.assertEqual(
                int(rows[0]["Sonuc"]),
                160
            )

if __name__ == "__main__":
    unittest.main()