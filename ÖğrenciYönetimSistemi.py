"""
PYTHON KAPSAMLI ÖRNEK PROGRAM
Tüm temel konuları içeren gerçek bir uygulama
Konu: Öğrenci Yönetim Sistemi
"""

# ==================== YORUMLAR ====================
# Bu program öğrenci yönetim sistemidir
# Tüm Python temellerini içerir

# ==================== DEĞİŞKENLER ve VERİ TİPLERİ ====================
okul_adi = "Python Lisesi"  # String
kurulis_yili = 2020  # Integer
ortalama_basari = 85.5  # Float
aktif_mi = True  # Boolean

# ==================== LİSTELER ====================
ogrenciler = ["Ahmet", "Ayşe", "Mehmet", "Zeynep"]
notlar = [85, 92, 78, 95]
dersler = ["Matematik", "Fizik", "Kimya"]

# ==================== TUPLE ====================
okul_koordinat = (41.0082, 28.9784)  # İstanbul koordinatları
sinif_seviyeleri = (9, 10, 11, 12)

# ==================== SET ====================
benzersiz_sehirler = {"İstanbul", "Ankara", "İzmir", "Bursa"}
aktif_kuleler = {1, 2, 3, 4, 5}

# ==================== DICTIONARY ====================
ogrenci_bilgileri = {
    "ad": "Ahmet Yılmaz",
    "numara": 1001,
    "sinif": 10,
    "ortalama": 85.5,
    "aktif": True
}

# ==================== SAYILAR ve OPERATÖRLER ====================
toplam_ogrenci = 120
yeni_kayit = 15
toplam_ogrenci = toplam_ogrenci + yeni_kayit  # 135

# Matematiksel işlemler
ders_saati = 40
gun_sayisi = 5
haftalik_saat = ders_saati * gun_sayisi
ortalama_gunluk = haftalik_saat / gun_sayisi

# ==================== CASTİNG ====================
sayi_str = "100"
sayi_int = int(sayi_str)  # String'den int'e
sayi_float = float(sayi_int)  # Int'den float'a
tekrar_str = str(sayi_float)  # Float'tan string'e

# ==================== STRINGS ====================
mesaj = f"Hoş geldiniz {okul_adi}!"
bilgi = f"Kuruluş: {kurulis_yili}, Başarı Oranı: %{ortalama_basari}"

# String işlemleri
buyuk_harf = okul_adi.upper()
kucuk_harf = okul_adi.lower()
uzunluk = len(okul_adi)

# ==================== BOOLEAN ====================
sistem_aktif = True
bakim_modu = False
giris_basarili = 10 > 5  # True
sifre_dogru = "1234" == "1234"  # True


# ==================== IF...ELSE ====================
def ogrenci_durumu(not_ortalamasi):
    if not_ortalamasi >= 85:
        return "Takdir Belgesi"
    elif not_ortalamasi >= 70:
        return "Teşekkür Belgesi"
    elif not_ortalamasi >= 50:
        return "Geçti"
    else:
        return "Kaldı"


# ==================== MATCH (Python 3.10+) ====================
def gun_programi(gun):
    match gun:
        case "Pazartesi":
            return "Matematik ve Fizik"
        case "Salı":
            return "Kimya ve Biyoloji"
        case "Çarşamba":
            return "Edebiyat ve Tarih"
        case _:
            return "Normal Program"


# ==================== WHILE LOOPS ====================
def devamsizlik_kontrol():
    devamsizlik = 0
    while devamsizlik < 10:
        devamsizlik += 1
        if devamsizlik == 5:
            print(f"Uyarı: {devamsizlik} gün devamsızlık")
    return "Devamsızlık limiti aşıldı!"


# ==================== FOR LOOPS ====================
def tum_ogrencileri_goster():
    print("\n=== ÖĞRENCİ LİSTESİ ===")
    for i, ogrenci in enumerate(ogrenciler, 1):
        print(f"{i}. {ogrenci} - Not: {notlar[i - 1]}")


def ders_programi():
    print("\n=== DERS PROGRAMI ===")
    for ders in dersler:
        print(f"- {ders}")


# ==================== FUNCTIONS ====================
def ortalama_hesapla(notlar_listesi):
    """Notların ortalamasını hesaplar"""
    toplam = sum(notlar_listesi)
    return toplam / len(notlar_listesi)


def ogrenci_ekle(isim, not_degeri):
    """Yeni öğrenci ekler"""
    ogrenciler.append(isim)
    notlar.append(not_degeri)
    return f"{isim} sisteme eklendi!"


# ==================== DECORATORS ====================
def bildirim_gonder(func):
    """Fonksiyon çalıştığında bildirim gönderir"""

    def wrapper(*args, **kwargs):
        print(f"⚡ {func.__name__} fonksiyonu çalıştırılıyor...")
        sonuc = func(*args, **kwargs)
        print(f"✓ {func.__name__} tamamlandı!")
        return sonuc

    return wrapper


@bildirim_gonder
def ogrenci_kaydet(ad, soyad):
    return f"{ad} {soyad} kaydedildi"


# ==================== RANGE ====================
def sinif_numaralari_olustur():
    """1001'den 1010'a kadar numara oluşturur"""
    return list(range(1001, 1011))


# ==================== LAMBDA ====================
# Not artırma fonksiyonu (lambda)
not_artir = lambda x: x + 5

# Notları sıralama
notlari_sirala = lambda liste: sorted(liste, reverse=True)

# İsim formatlama
isim_formatla = lambda ad, soyad: f"{ad.upper()} {soyad.upper()}"

# ==================== ARRAYS (Liste olarak) ====================
sinif_mevcutlari = [30, 28, 32, 25, 30]
toplam_mevcut = sum(sinif_mevcutlari)
ortalama_mevcut = toplam_mevcut / len(sinif_mevcutlari)


# ==================== OOP - CLASSES/OBJECTS ====================
class Ogrenci:
    """Öğrenci sınıfı"""

    # Class variable
    okul = "Python Lisesi"

    def __init__(self, ad, soyad, numara, sinif):
        """Constructor - Başlangıç değerleri"""
        self.ad = ad
        self.soyad = soyad
        self.numara = numara
        self.sinif = sinif
        self.notlar = []

    def tam_ad(self):
        """Tam adı döndürür"""
        return f"{self.ad} {self.soyad}"

    def not_ekle(self, ders, not_degeri):
        """Not ekler"""
        self.notlar.append({"ders": ders, "not": not_degeri})

    def ortalama_getir(self):
        """Not ortalamasını hesaplar"""
        if not self.notlar:
            return 0
        toplam = sum(n["not"] for n in self.notlar)
        return toplam / len(self.notlar)

    def bilgileri_goster(self):
        """Öğrenci bilgilerini gösterir"""
        return f"""
        Ad Soyad: {self.tam_ad()}
        Numara: {self.numara}
        Sınıf: {self.sinif}
        Ortalama: {self.ortalama_getir():.2f}
        """


# ==================== INHERITANCE ====================
class OzelOgrenci(Ogrenci):
    """Özel yetenekli öğrenci (Ogrenci sınıfından türetildi)"""

    def __init__(self, ad, soyad, numara, sinif, yetenek):
        super().__init__(ad, soyad, numara, sinif)
        self.yetenek = yetenek
        self.oduller = []

    def odul_ekle(self, odul):
        """Ödül ekler"""
        self.oduller.append(odul)

    def bilgileri_goster(self):
        """Öğrenci bilgilerini özel yetenek ile gösterir"""
        temel_bilgi = super().bilgileri_goster()
        return f"{temel_bilgi}        Özel Yetenek: {self.yetenek}\n        Ödüller: {len(self.oduller)}"


# ==================== ITERATORS ====================
class NotDefteri:
    """Not defteri iterator"""

    def __init__(self, notlar):
        self.notlar = notlar
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < len(self.notlar):
            sonuc = self.notlar[self.index]
            self.index += 1
            return sonuc
        else:
            raise StopIteration


# ==================== POLYMORPHISM ====================
class Kisi:
    """Temel Kişi sınıfı"""

    def tanitim(self):
        return "Ben bir kişiyim"


class OgrenciPolymorphism(Kisi):
    """Öğrenci - Kişi sınıfından türetildi"""

    def tanitim(self):
        return "Ben bir öğrenciyim"


class Ogretmen(Kisi):
    """Öğretmen - Kişi sınıfından türetildi"""

    def tanitim(self):
        return "Ben bir öğretmenim"


# ==================== PROGRAM ÇALIŞTIRMA ====================
def programi_calistir():
    print("=" * 50)
    print(f"   {okul_adi.upper()} - ÖĞRENCİ YÖNETİM SİSTEMİ")
    print("=" * 50)

    # Listelerle çalışma
    tum_ogrencileri_goster()
    ders_programi()

    # Fonksiyonlar
    ort = ortalama_hesapla(notlar)
    print(f"\n📊 Sınıf Ortalaması: {ort:.2f}")

    # Lambda kullanımı
    print(f"\n📈 En yüksek not: {max(notlar)}")
    artmis_notlar = [not_artir(n) for n in notlar]
    print(f"5 puan eklenirse notlar: {artmis_notlar}")

    # OOP - Nesne oluşturma
    print("\n" + "=" * 50)
    print("   YENİ ÖĞRENCİ KAYDI")
    print("=" * 50)

    ogrenci1 = Ogrenci("Ali", "Kaya", 1001, 10)
    ogrenci1.not_ekle("Matematik", 85)
    ogrenci1.not_ekle("Fizik", 90)
    ogrenci1.not_ekle("Kimya", 88)
    print(ogrenci1.bilgileri_goster())

    # Inheritance
    ozel_ogrenci = OzelOgrenci("Ayşe", "Demir", 1002, 11, "Matematik Olimpiyatları")
    ozel_ogrenci.not_ekle("Matematik", 98)
    ozel_ogrenci.not_ekle("Fizik", 95)
    ozel_ogrenci.odul_ekle("Altın Madalya")
    ozel_ogrenci.odul_ekle("Birincilik Ödülü")
    print(ozel_ogrenci.bilgileri_goster())

    # Polymorphism
    print("\n" + "=" * 50)
    print("   POLYMORPHİSM ÖRNEĞİ")
    print("=" * 50)

    kisiler = [Kisi(), OgrenciPolymorphism(), Ogretmen()]
    for kisi in kisiler:
        print(f"- {kisi.tanitim()}")

    # Iterator
    print("\n" + "=" * 50)
    print("   NOT DEFTERİ (ITERATOR)")
    print("=" * 50)

    not_defteri = NotDefteri([85, 90, 78, 92, 88])
    for i, not_degeri in enumerate(not_defteri, 1):
        print(f"Not {i}: {not_degeri}")

    # If-Else kullanımı
    print("\n" + "=" * 50)
    print("   ÖĞRENCI DURUMLARI")
    print("=" * 50)

    for ogrenci, not_ort in zip(ogrenciler, notlar):
        durum = ogrenci_durumu(not_ort)
        print(f"{ogrenci}: {not_ort} puan - {durum}")

    # Decorator kullanımı
    print("\n" + "=" * 50)
    print("   DECORATOR ÖRNEĞİ")
    print("=" * 50)

    ogrenci_kaydet("Mehmet", "Özkan")

    print("\n" + "=" * 50)
    print("   PROGRAM TAMAMLANDI")
    print("=" * 50)


# Programı çalıştır
if __name__ == "__main__":
    programi_calistir()