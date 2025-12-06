"""
KİŞİSEL FİNANS YÖNETİM SİSTEMİ
Tüm Python temel konularını kapsayan kapsamlı proje

Kullanılan Konular:
✓ Variables & Data Types
✓ Strings & String Methods
✓ Numbers & Operators
✓ Lists, Tuples, Sets, Dictionaries
✓ If-Else & Match
✓ While & For Loops
✓ Functions
✓ Lambda
✓ Decorators
✓ Range
✓ List Comprehension
"""

import datetime
from typing import List, Dict


# ============================================
# DECORATOR: İşlem zamanını kaydet
# ============================================
def islem_zamani_kaydet(fonksiyon):
    """Dekoratör: Her işlemin zamanını kaydeder"""

    def wrapper(*args, **kwargs):
        zaman = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"\n[{zaman}] İşlem gerçekleştiriliyor...")
        sonuc = fonksiyon(*args, **kwargs)
        return sonuc

    return wrapper


# ============================================
# ANA SINIF: FinansYonetici
# ============================================
class FinansYonetici:
    """Kişisel finans yönetim sistemi ana sınıfı"""

    def __init__(self):
        # Dictionary: Kullanıcı bilgileri
        self.kullanici = {
            "isim": "",
            "bakiye": 0.0,
            "para_birimi": "TL"
        }

        # List: Gelir kayıtları
        self.gelirler = []

        # List: Gider kayıtları
        self.giderler = []

        # Dictionary: Kategoriler
        self.kategoriler = {
            "gelir": ["Maaş", "Freelance", "Yatırım", "Hediye", "Diğer"],
            "gider": ["Market", "Kira", "Ulaşım", "Eğlence", "Sağlık", "Diğer"]
        }

        # Set: Hedefler (tekrarsız)
        self.hedefler = set()

        # Tuple: Sabit değerler
        self.PARA_BIRIMLERI = ("TL", "USD", "EUR", "GBP")
        self.RENK_KODLARI = ("🟢", "🔴", "🟡", "🔵")

    # ============================================
    # KULLANICI YÖNETİMİ
    # ============================================

    def kullanici_olustur(self):
        """Yeni kullanıcı oluştur - String, Input kullanımı"""
        print("\n" + "=" * 50)
        print("YENİ KULLANICI OLUŞTUR".center(50))
        print("=" * 50)

        # String işlemleri
        isim = input("Adınız Soyadınız: ").strip().title()

        # While döngüsü: Geçerli bakiye girişi
        while True:
            try:
                bakiye = float(input("Başlangıç bakiyeniz (TL): "))
                if bakiye < 0:
                    print("❌ Bakiye negatif olamaz!")
                    continue
                break
            except ValueError:
                print("❌ Lütfen geçerli bir sayı girin!")

        # Match-Case: Para birimi seçimi
        print("\nPara birimi seçin:")
        for i, birim in enumerate(self.PARA_BIRIMLERI, 1):
            print(f"{i}. {birim}")

        secim = input("Seçiminiz (1-4): ")

        match secim:
            case "1":
                para_birimi = "TL"
            case "2":
                para_birimi = "USD"
            case "3":
                para_birimi = "EUR"
            case "4":
                para_birimi = "GBP"
            case _:
                para_birimi = "TL"
                print("⚠️ Geçersiz seçim, varsayılan TL seçildi.")

        # Dictionary güncelleme
        self.kullanici["isim"] = isim
        self.kullanici["bakiye"] = bakiye
        self.kullanici["para_birimi"] = para_birimi

        print(f"\n✅ Hoş geldin {isim}! Hesabın oluşturuldu.")
        print(f"💰 Başlangıç bakiyeniz: {bakiye:.2f} {para_birimi}")

    # ============================================
    # GELİR YÖNETİMİ
    # ============================================

    @islem_zamani_kaydet
    def gelir_ekle(self):
        """Gelir ekle - List, Dictionary kullanımı"""
        print("\n" + "-" * 50)
        print("GELİR EKLE")
        print("-" * 50)

        # For döngüsü ile kategorileri göster
        print("\nKategoriler:")
        for i, kategori in enumerate(self.kategoriler["gelir"], 1):
            print(f"{i}. {kategori}")

        # Input ve validation
        kategori_index = int(input("\nKategori seçin (1-5): ")) - 1
        kategori = self.kategoriler["gelir"][kategori_index]

        tutar = float(input("Tutar: "))
        aciklama = input("Açıklama: ")

        # Dictionary oluştur ve listeye ekle
        gelir = {
            "kategori": kategori,
            "tutar": tutar,
            "aciklama": aciklama,
            "tarih": datetime.datetime.now().strftime("%Y-%m-%d"),
            "tip": "gelir"
        }

        self.gelirler.append(gelir)
        self.kullanici["bakiye"] += tutar

        print(f"\n✅ {tutar:.2f} {self.kullanici['para_birimi']} gelir eklendi!")
        print(f"💰 Yeni bakiye: {self.kullanici['bakiye']:.2f}")

    # ============================================
    # GİDER YÖNETİMİ
    # ============================================

    @islem_zamani_kaydet
    def gider_ekle(self):
        """Gider ekle - Operators, Boolean kullanımı"""
        print("\n" + "-" * 50)
        print("GİDER EKLE")
        print("-" * 50)

        # Kategorileri göster
        print("\nKategoriler:")
        for i, kategori in enumerate(self.kategoriler["gider"], 1):
            print(f"{i}. {kategori}")

        kategori_index = int(input("\nKategori seçin (1-6): ")) - 1
        kategori = self.kategoriler["gider"][kategori_index]

        tutar = float(input("Tutar: "))

        # Boolean ve operatörler: Yeterli bakiye kontrolü
        yeterli_bakiye = self.kullanici["bakiye"] >= tutar

        if not yeterli_bakiye:
            print(f"\n❌ Yetersiz bakiye!")
            print(f"Mevcut: {self.kullanici['bakiye']:.2f} {self.kullanici['para_birimi']}")
            print(f"Gerekli: {tutar:.2f} {self.kullanici['para_birimi']}")
            return

        aciklama = input("Açıklama: ")

        # Gider ekle
        gider = {
            "kategori": kategori,
            "tutar": tutar,
            "aciklama": aciklama,
            "tarih": datetime.datetime.now().strftime("%Y-%m-%d"),
            "tip": "gider"
        }

        self.giderler.append(gider)
        self.kullanici["bakiye"] -= tutar

        print(f"\n✅ {tutar:.2f} {self.kullanici['para_birimi']} gider kaydedildi!")
        print(f"💰 Kalan bakiye: {self.kullanici['bakiye']:.2f}")

    # ============================================
    # RAPORLAMA - Lambda & List Comprehension
    # ============================================

    def ozet_rapor(self):
        """Özet rapor - Lambda, list comprehension, sum"""
        print("\n" + "=" * 50)
        print("ÖZET RAPOR".center(50))
        print("=" * 50)

        # Lambda ile toplam hesaplama
        toplam_gelir = sum(map(lambda x: x["tutar"], self.gelirler))
        toplam_gider = sum(map(lambda x: x["tutar"], self.giderler))
        net_bakiye = toplam_gelir - toplam_gider

        # List comprehension ile filtreleme
        bugun = datetime.datetime.now().strftime("%Y-%m-%d")
        bugunun_giderleri = [g for g in self.giderler if g["tarih"] == bugun]
        bugunun_gelirleri = [g for g in self.gelirler if g["tarih"] == bugun]

        print(f"\n👤 Kullanıcı: {self.kullanici['isim']}")
        print(f"💰 Güncel Bakiye: {self.kullanici['bakiye']:.2f} {self.kullanici['para_birimi']}")
        print(f"\n📊 Genel Durum:")
        print(f"   🟢 Toplam Gelir: {toplam_gelir:.2f}")
        print(f"   🔴 Toplam Gider: {toplam_gider:.2f}")
        print(f"   {'🟢' if net_bakiye >= 0 else '🔴'} Net Durum: {net_bakiye:.2f}")

        print(f"\n📅 Bugünün İşlemleri:")
        print(f"   Gelir: {len(bugunun_gelirleri)} işlem")
        print(f"   Gider: {len(bugunun_giderleri)} işlem")

        # If-else: Durum analizi
        if net_bakiye > 0:
            print(f"\n✅ Harika! Gelirleriniz giderlerinizden fazla.")
        elif net_bakiye == 0:
            print(f"\n⚠️ Gelir ve giderleriniz denk.")
        else:
            print(f"\n❌ Dikkat! Giderleriniz gelirlerinizden fazla.")

    def detayli_rapor(self):
        """Detaylı rapor - For döngüsü, enumerate"""
        print("\n" + "=" * 50)
        print("DETAYLI RAPOR".center(50))
        print("=" * 50)

        # Gelirler
        if self.gelirler:
            print("\n🟢 GELİRLER:")
            for i, gelir in enumerate(self.gelirler, 1):
                print(f"{i}. [{gelir['tarih']}] {gelir['kategori']}")
                print(f"   {gelir['tutar']:.2f} {self.kullanici['para_birimi']} - {gelir['aciklama']}")
        else:
            print("\n🟢 Henüz gelir kaydı yok.")

        # Giderler
        if self.giderler:
            print("\n🔴 GİDERLER:")
            for i, gider in enumerate(self.giderler, 1):
                print(f"{i}. [{gider['tarih']}] {gider['kategori']}")
                print(f"   {gider['tutar']:.2f} {self.kullanici['para_birimi']} - {gider['aciklama']}")
        else:
            print("\n🔴 Henüz gider kaydı yok.")

    def kategori_analizi(self):
        """Kategoriye göre analiz - Dictionary, Lambda, sorted"""
        print("\n" + "=" * 50)
        print("KATEGORİ ANALİZİ".center(50))
        print("=" * 50)

        # Dictionary ile kategori toplamları
        gider_kategorileri = {}

        for gider in self.giderler:
            kategori = gider["kategori"]
            tutar = gider["tutar"]

            if kategori in gider_kategorileri:
                gider_kategorileri[kategori] += tutar
            else:
                gider_kategorileri[kategori] = tutar

        # Lambda ile sıralama (büyükten küçüğe)
        sirali_kategoriler = sorted(
            gider_kategorileri.items(),
            key=lambda x: x[1],
            reverse=True
        )

        print("\n📊 Gider Kategorileri (En çoktan aza):")
        for kategori, toplam in sirali_kategoriler:
            yuzde = (toplam / sum(gider_kategorileri.values())) * 100
            print(f"   {kategori}: {toplam:.2f} ({yuzde:.1f}%)")

    # ============================================
    # HEDEF YÖNETİMİ - Set kullanımı
    # ============================================

    def hedef_ekle(self):
        """Hedef ekle - Set kullanımı"""
        print("\n" + "-" * 50)
        print("HEDEF EKLE")
        print("-" * 50)

        hedef = input("Hedef açıklaması: ")
        tutar = float(input("Hedef tutar: "))

        # Tuple olarak kaydet
        hedef_tuple = (hedef, tutar)
        self.hedefler.add(hedef_tuple)

        print(f"✅ Hedef eklendi!")

    def hedefleri_goster(self):
        """Hedefleri göster - Set, Range kullanımı"""
        print("\n" + "=" * 50)
        print("HEDEFLERİM".center(50))
        print("=" * 50)

        if not self.hedefler:
            print("\n❌ Henüz hedef eklenmemiş.")
            return

        # Set'i listeye çevir ve göster
        hedef_listesi = list(self.hedefler)

        for i in range(len(hedef_listesi)):
            hedef, tutar = hedef_listesi[i]
            eksik = tutar - self.kullanici["bakiye"]

            if eksik <= 0:
                print(f"\n✅ {i + 1}. {hedef}")
                print(f"   Hedef: {tutar:.2f} - TAMAMLANDI!")
            else:
                yuzde = (self.kullanici["bakiye"] / tutar) * 100
                print(f"\n🎯 {i + 1}. {hedef}")
                print(f"   Hedef: {tutar:.2f}")
                print(f"   Mevcut: {self.kullanici['bakiye']:.2f}")
                print(f"   Eksik: {eksik:.2f} ({yuzde:.1f}%)")

    # ============================================
    # YARDIMCI FONKSİYONLAR
    # ============================================

    def bakiye_goster(self):
        """Basit bakiye gösterimi"""
        print(f"\n💰 Bakiye: {self.kullanici['bakiye']:.2f} {self.kullanici['para_birimi']}")

    def verileri_sifirla(self):
        """Tüm verileri sıfırla"""
        onay = input("\n⚠️ Tüm veriler silinecek! Emin misiniz? (evet/hayır): ")

        if onay.lower() == "evet":
            self.gelirler.clear()
            self.giderler.clear()
            self.hedefler.clear()
            self.kullanici["bakiye"] = 0.0
            print("✅ Tüm veriler sıfırlandı!")
        else:
            print("❌ İşlem iptal edildi.")


# ============================================
# ANA MENÜ
# ============================================

def ana_menu():
    """Ana program döngüsü"""
    sistem = FinansYonetici()
    sistem.kullanici_olustur()

    while True:
        print("\n" + "=" * 50)
        print("KİŞİSEL FİNANS YÖNETİMİ".center(50))
        print("=" * 50)
        print("1. 💰 Bakiye Göster")
        print("2. 📈 Gelir Ekle")
        print("3. 📉 Gider Ekle")
        print("4. 📊 Özet Rapor")
        print("5. 📋 Detaylı Rapor")
        print("6. 📊 Kategori Analizi")
        print("7. 🎯 Hedef Ekle")
        print("8. 🎯 Hedefleri Göster")
        print("9. 🗑️  Verileri Sıfırla")
        print("0. 🚪 Çıkış")

        secim = input("\nSeçiminiz (0-9): ")

        # Match-case ile menü kontrolü
        match secim:
            case "1":
                sistem.bakiye_goster()
            case "2":
                sistem.gelir_ekle()
            case "3":
                sistem.gider_ekle()
            case "4":
                sistem.ozet_rapor()
            case "5":
                sistem.detayli_rapor()
            case "6":
                sistem.kategori_analizi()
            case "7":
                sistem.hedef_ekle()
            case "8":
                sistem.hedefleri_goster()
            case "9":
                sistem.verileri_sifirla()
            case "0":
                print("\n👋 Görüşmek üzere!")
                break
            case _:
                print("\n❌ Geçersiz seçim!")

        input("\nDevam etmek için Enter'a basın...")


# ============================================
# PROGRAMI BAŞLAT
# ============================================

if __name__ == "__main__":
    print("""
    ╔════════════════════════════════════════╗
    ║  KİŞİSEL FİNANS YÖNETİM SİSTEMİ       ║
    ║  Tüm Python Konularını Kapsıyor       ║
    ╚════════════════════════════════════════╝
    """)
    ana_menu()