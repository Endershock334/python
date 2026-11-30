# GÖREV 2 | Sayıyı Tahmin Et!

# Süre: 15 dakika
# Zorluk: Kolay – Orta

# Öğrenciden istenen: Bilgisayar 1–5 arasında gizli bir sayı belirlesin. 
# Oyuncu bu sayıyı tahmin etsin. Kontrol işlemi bir fonksiyon içerisinde yapılsın.
# Yanlış tahminde oyuncuya sayının daha büyük veya daha küçük olduğu söylensin

import random

def tahmin_kontrol(tahmin, gizli):
    if tahmin == gizli:
        print("Tebrikler! Doğru tahmin.")
    elif tahmin < gizli:
        print("Daha büyük bir sayı tahmin et.")
    else:
        print("Daha küçük bir sayı tahmin et.")    

gizli_sayi = random.randint(1, 5)  
tahmin = int(input("1–5 arasında bir sayı tahmin et: "))
tahmin_kontrol(tahmin, gizli_sayi)