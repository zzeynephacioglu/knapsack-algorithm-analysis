# 0/1 Sırt Çantası Problemi

Bu proje, Algoritma Analizi ve Tasarımı dersi kapsamında 0/1 sırt çantası probleminin farklı algoritmalarla çözülmesi ve karşılaştırılması amacıyla hazırlanmıştır.

## Kullanılan Algoritmalar

- Brute Force (Kaba Kuvvet)
- Greedy (Açgözlü)
- Backtracking (Budamalı Geri İzleme)
- Dynamic Programming Top-Down
- Dynamic Programming Bottom-Up

## Kurulum

Proje Python 3 ile geliştirilmiştir. Terminalde proje klasörüne geçildikten sonra gerekli kütüphaneler aşağıdaki komutla kurulabilir:

```bash
python -m pip install -r requirements.txt
```

## Projenin Çalıştırılması

Ana menüyü çalıştırmak için:

```bash
python main.py
```

Otomatik testleri çalıştırmak için:

```bash
python -m unittest discover -s tests -v
```

Performans deneylerini yeniden gerçekleştirmek için:

```bash
python benchmark.py
```

Gerçek hayat uygulamasını çalıştırmak için:

```bash
python real_world_problem.py
```

Deney sonuçlarının analizi ve grafiklerin oluşturulması için `analysis.ipynb` dosyası Jupyter Notebook veya Visual Studio Code üzerinden açılabilir.

## Proje Yapısı

| Dosya veya klasör | Açıklama |
|---|---|
| `algorithms/` | Algoritmaların kaynak kodları |
| `tests/` | Otomatik doğrulama testleri |
| `results/` | Deney ve analiz sonuçları (CSV) |
| `results/graphs/` | Deneysel performans grafikleri |
| `main.py` | Ana menü |
| `config.py` | Deney parametreleri ve ayarlar |
| `data_generator.py` | Rastgele girdi üretimi |
| `utils.py` | Yardımcı fonksiyonlar |
| `benchmark.py` | Performans deneyleri |
| `real_world_problem.py` | Tekstil sektöründe koli optimizasyonu uygulaması |
| `analysis.ipynb` | Deney sonuçlarının analizi |
| `requirements.txt` | Gerekli Python kütüphaneleri |

## Deneysel Çalışma

Algoritmalar ilişkisiz ve güçlü ilişkili girdiler üzerinde karşılaştırılmıştır. Her deney koşulu için beş tekrar yapılmış ve toplam 830 ölçüm elde edilmiştir. Çalışma süreleri, teorik karmaşıklık oranları ve Greedy algoritmasının optimum değerden yüzde sapması incelenmiştir.

Gerçek hayat uygulamasında 30 ürün paketinden koli kapasitesine uygun seçim yapılarak toplam satış değerinin maksimuma çıkarılması amaçlanmıştır. Greedy ve DP Bottom-Up sonuçları karşılaştırılmıştır.

Mevcut deney sonuçları `results/` klasöründe bulunmaktadır. Benchmark yeniden çalıştırıldığında mevcut ölçüm dosyası üzerine yazılabileceğinden, yalnızca sonuçları incelemek için deneylerin yeniden çalıştırılması gerekli değildir.
