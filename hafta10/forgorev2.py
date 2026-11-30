# GÖREV 2 | Oyuna Puan Sistemi Ekle

# Süre: 12 dakika
# Zorluk: Orta

# Öğrenciden istenen: Sayı tahmin oyununa puan sistemi ekle.

# İlk denemede doğru tahmin: 30 puan
# İkinci denemede doğru tahmin: 20 puan
# Üçüncü denemede doğru tahmin: 10 puan

# Bilemezse: 0 puan

# Puanı hesaplamak için fonksiyon kullanılmalı.

import random

def kontrol(tahmin, gizli):
    return tahmin == gizli

def puan_hesapla(tahmin_sayisi):
    if tahmin_sayisi == 1:
        return 30
    elif tahmin_sayisi == 2:
        return 20
    elif tahmin_sayisi == 3:
        return 10
    else:
        return 0
    



gizli = random.randint(1,10)
kazandi = False

for hak in range(1,4):
    tahmin = int(input("Tahminin: "))

    if kontrol(tahmin,gizli):
        print("Tebrikler Kazandınız!")
        kazandi = True
        break # eğer bir döngü varsa ve o döngü kendi içinde break ile karşılaşırsa ne olursa olsun döngü kırılır.
    else:
        print("Yanlış Tahmin!")

if not kazandi:
    print("Kaybettin, Sayı:", gizli)

print("Puanınız:", puan_hesapla(tahmin))