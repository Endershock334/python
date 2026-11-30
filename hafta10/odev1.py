# KISA ÖDEV | Şanslı Sayılar

# Tahmini süre: 5–10 dakika

# Öğrencilerden rastgele üretilen iki sayıyı toplayan bir fonksiyon yazmaları istenir.

# Eğitmen çözümü

import random

import random

def sayı1():
    return random.randint(0, 100)

sonuc1 = sayı1()
print(sonuc1)

# Erken bitiren öğrenciler iki zar atsın ve toplamlarını hesaplasın.

def sayı2():
    return random.randint(0, 100)

sonuc2 = sayı2()
print(sonuc2)

print("Rastgele seçilen sayıların toplamı:", sonuc1 + sonuc2)