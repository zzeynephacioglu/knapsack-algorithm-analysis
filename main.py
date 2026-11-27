from data_generator import oge_uret
#data_generator modulunden oge_uret fonksiyonunu içeri aktariyor

#Test icin 5 oge uretir
ogeler = oge_uret(
    5, 
    "guclu_iliskili", #Olusturulacak verinin tipi
    seed=42 #Rastgele sayilarin tekrar uretilmesini saglar
)

print(ogeler) #Uretilen oge listesni yazdirir