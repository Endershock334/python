# GÖREV 2 | Gizli Kasa Oyunu

# Süre: 17 dakika
# Zorluk: Orta

# Proje Senaryosu
# Bir hazinenin bulunduğu gizli kasa var. Bilgisayar 1 ile 10 arasında rastgele bir şifre oluşturuyor.
# Oyuncu üç denemede bu şifreyi bulmaya çalışacak.

# Öğrenciden İstenenler
# - random kullanarak şifre oluştur.
# - sifre_kontrol fonksiyonu yaz.
# - Oyuncuya üç deneme hakkı ver.
# - Doğru tahminde oyunu bitir.
# - Yanlış tahminlerde ipucu göster.

import random

def sifre_kontrol(tahmin, gizli_sifre):
    if tahmin == gizli_sifre:
        return "doğru"
    elif tahmin < gizli_sifre:
        return "daha büyük bir sayı"
    else:
        return "daha küçük bir sayı"

gizli_sifre = random.randint(1, 10)
deneme_hakkı = 3

tahmin = input("Tahmin ettiğiniz sayı nedir: ")
    if tahmin == gizli_sifre:
            return "doğru"
        elif tahmin < gizli_sifre:
            return "daha büyük bir sayı"
        else:
            return "daha küçük bir sayı"



