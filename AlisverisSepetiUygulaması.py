# ADIM 1: Ürün listesi
urunler = [
    (1, "Laptop", 15000),
    (2, "Mouse", 250),
    (3, "Klavye", 500),
    (4, "Monitör", 3000),
    (5, "Kulaklık", 750)
]

# ADIM 2: Boş sepet
sepet = {}


# ADIM 3: Ürün listeleme
def urunleri_listele():
    print("\n--- MEVCUT ÜRÜNLER ---")
    for urun in urunler:
        print(f"{urun[0]} - {urun[1]} - {urun[2]}₺")


# ADIM 4-7: Sepete ekleme
def sepete_ekle():
    urunleri_listele()
    try:
        urun_id = int(input("\nEklemek istediğiniz ürün ID: "))
        adet = int(input("Adet: "))

        # ADIM 5: Ürünü bul
        secilen_urun = None
        for urun in urunler:
            if urun[0] == urun_id:
                secilen_urun = urun
                break

        # ADIM 6: Sepete ekle
        if secilen_urun:
            if secilen_urun[1] in sepet:
                sepet[secilen_urun[1]]["adet"] += adet
            else:
                sepet[secilen_urun[1]] = {
                    "adet": adet,
                    "fiyat": secilen_urun[2]
                }
            print(f"{adet} adet {secilen_urun[1]} sepete eklendi!")
        else:
            print("Geçersiz ürün ID!")

    except ValueError:
        print("Lütfen geçerli bir sayı girin!")


# ADIM 8: Sepeti göster
def sepeti_goster():
    if not sepet:
        print("\nSepetiniz boş!")
        return

    print("\n--- ALIŞVERİŞ SEPETİNİZ ---")
    toplam = 0
    for urun_adi, bilgiler in sepet.items():
        urun_toplam = bilgiler["adet"] * bilgiler["fiyat"]
        print(f"{urun_adi} - {bilgiler['adet']} adet x {bilgiler['fiyat']}₺ = {urun_toplam}₺")
        toplam += urun_toplam

    print(f"TOPLAM TUTAR: {toplam}₺")


# ADIM 9: Ana program
def main():
    while True:
        print("\n" + "=" * 30)
        print("ALIŞVERİŞ SEPETİ UYGULAMASI")
        print("1 - Ürünleri Listele")
        print("2 - Sepete Ekle")
        print("3 - Sepeti Göster")
        print("4 - Çıkış")

        secim = input("Seçiminiz (1-4): ")

        match secim:
            case "1":
                urunleri_listele()
            case "2":
                sepete_ekle()
            case "3":
                sepeti_goster()
            case "4":
                print("Teşekkür ederiz!")
                break
            case _:
                print("Geçersiz seçim!")


# Programı başlat
if __name__ == "__main__":
    main()