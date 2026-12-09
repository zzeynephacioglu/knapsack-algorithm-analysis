def dp_bottom_up(ogeler, kapasite):
    n = len(ogeler)

    #Tablo olusturuyoruz, ilk satir ve sutun 0 olacak
    dp = [
        [0] * (kapasite + 1)
        for _ in range(n + 1)
    ]

    #Tabloyu dolduruyoruz
    for i in range(1, n + 1): #Ogeler uzerinde donuyoruz (satirlar)
        for k in range(1, kapasite + 1): #Kapasite uzerinde donuyoruz (sutunlar)
            agirlik = ogeler[i - 1][0] #Diziler 0'dan basladigi icin i-1 yapiyoruz
            deger = ogeler[i - 1][1] 
            
            if agirlik <= k: #Eger ogeyi alabilirsek
                dp[i][k] = max(deger + dp[i - 1][k - agirlik], dp[i - 1][k]) #Ogeyi alirsak max deger elde ederiz
            else:
                dp[i][k] = dp[i - 1][k] #Ogeyi alamazsak o anki degeri aliriz
    
    return dp[n][kapasite] #Tablonun son degeri bize maksimum degeri verir