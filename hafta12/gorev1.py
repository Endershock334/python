#GÖREV 1 | Karakter Hasar Alıyor

#Süre: 10 dakika
#Zorluk: Kolay

#Öğrenciden İstenenler

#hasar_al fonksiyonu oluştur.

#can ve hasar parametrelerini kullan.

#Alınan hasarı mevcut candan çıkar.

#Kalan canı return ile döndür.

def hasar_al(can, hasar):
    return can - hasar



print("Alınan hasar sonrası kalan can:", hasar_al(3, 5))

# ⭐ Bonus – Can Sıfırın Altına Düşmesin

def hasar_al(can, hasar):
    kalan_can = can - hasar
    return max(0, kalan_can)
