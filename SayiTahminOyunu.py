# ADIM 1: Random modülü
import random


# ADIM 2-9: Ana oyun fonksiyonu
def sayi_tahmin_oyunu():
    # ADIM 2: Başlangıç mesajı
    print("🎯 SAYI TAHMİN OYUNUNA HOŞGELDİNİZ!")
    print("1 ile 100 arasında bir sayı tuttum.")

    # ADIM 3: Değişkenler
    tutulan_sayi = random.randint(1, 100)
    tahmin_sayisi = 0
    maksimum_tahmin = 7

    print(f"Toplam {maksimum_tahmin} hakkınız var!")

    # ADIM 4: Ana döngü
    while tahmin_sayisi < maksimum_tahmin:
        kalan_hak = maksimum_tahmin - tahmin_sayisi
        print(f"\nKalan tahmin hakkınız: {kalan_hak}")

        # ADIM 5-8: Tahmin alma ve kontrol
        try:
            # ADIM 5: Tahmin al
            tahmin = int(input("Tahmininiz: "))
            tahmin_sayisi += 1

            # ADIM 6-7: Tahmini kontrol et
            if tahmin < tutulan_sayi:
                print("⬆️ Daha BÜYÜK bir sayı tahmin edin!")
            elif tahmin > tutulan_sayi:
                print("⬇️ Daha KÜÇÜK bir sayı tahmin edin!")
            else:
                # Doğru tahmin
                print(f"🎉 TEBRİKLER! {tahmin_sayisi}. denemede bildiniz!")
                print(f"Puanınız: {100 - (tahmin_sayisi - 1) * 10}")
                break

        except ValueError:
            # ADIM 8: Geçersiz girdi
            print("❌ Lütfen geçerli bir sayı girin!")
            continue

    # ADIM 9: Kaybetme durumu
    else:
        print(f"\n💔 Maalesef bilemediniz! Tutulan sayı: {tutulan_sayi}")


# ADIM 10-11: Tekrar oynatma
def main():
    while True:
        sayi_tahmin_oyunu()

        tekrar = input("\nTekrar oynamak ister misiniz? (e/h): ").lower()

        match tekrar:
            case "e" | "evet":
                continue
            case "h" | "hayır":
                print("Oynadığınız için teşekkürler!")
                break
            case _:
                print("Geçersiz cevap, program sonlandırılıyor.")
                break


# ADIM 12: Başlat
if __name__ == "__main__":
    main()