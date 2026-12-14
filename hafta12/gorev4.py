# GÖREV 4 | Savaş Arenası – Üç Tur Hayatta Kal!

# Süre: 17 dakika
# Zorluk: Orta

# Proje Senaryosu
# Oyuncu bir savaş arenasına girmiştir. Düşman üç tur boyunca saldıracaktır.
# Düşmanın her saldırısı rastgele 10–20 hasar verir.

# Sizeden İstenenler:
# - Oyuncunun başlangıç canı 50 olsun.
# - hasar_al fonksiyonunu kullan.
# - Her tur düşman rastgele hasar versin.
# - Oyuncunun kalan canını göster.
# - Can sıfır olursa savaş bitsin.
# - Üç tur hayatta kalırsa oyuncu kazansın.

import random

can = 50

def hasar_al(can, hasar):
    return can-hasar

for tur in range(1,4):
    hasar = random.randint(10,30)
    can = hasar_al(can, hasar)
    print(can)

if can <= 0:
    print("kaybettin")
else:
    print("kazandın")