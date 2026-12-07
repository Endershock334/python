# GÖREV 2 | Şifre Kontrol Sistemi

# Süre: 15 dakika
# Zorluk: Kolay – Orta

# Öğrenciden İstenenler

# Bir kasanın gizli şifresi bulunuyor.
# - sifre_kontrol fonksiyonu oluştur.
# - Kullanıcının tahminini ve gizli şifreyi parametre olarak al.
# - Şifre doğruysa "Kasa açıldı!", yanlışsa "Yanlış şifre!" döndür.

def sifre_kontrol(tahmin, gizli_sifre):
    if tahmin == gizli_sifre:
        return "Kasa açıldı!"
    else:
        return "Yanlış şifre!"
    
sonuc = input("Kasa şifresini tahmin et: ")
print(sifre_kontrol(sonuc, "1234"))