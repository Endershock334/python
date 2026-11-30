# GÖREV 1 | Zar Atma Oyunu


# Öğrenciden istenen: zar_at isimli fonksiyon oluştur. Fonksiyon rastgele 1–6 arasında sayı üretsin ve sonucu return ile döndürsün.
import random

def zar_at():
    return random.randint(1, 6)

sonuc1 = zar_at()
print(sonuc1)

# Erken bitiren öğrenciler iki zar atsın ve toplamlarını hesaplasın.

def zar_at2():
    return random.randint(1, 6)

sonuc2 = zar_at2()
print(sonuc2)

print("Toplam zar:", sonuc1 + sonuc2)