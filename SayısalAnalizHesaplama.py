import time
from functools import wraps
def zamanlayıcı(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        baslangic = time.time()
        sonuc = func(*args, **kwargs)
        sure = time.time() - baslangic
        print(f" işlem süresi : {sure:.4f} saniye ")
        return sonuc
    return wrapper
@zamanlayıcı
def sayisal_analiz(baslangic,bitis):#Belirli aralıktaki sayıları analiz eder
    sayilar = list(range(baslangic,bitis + 1))
    print(f"\n {baslangic} - {bitis} ARASI SAYISAL ANALİZ ")
    print("="*50)

    toplam = sum(sayilar)
    ortalama = toplam / len(sayilar)

    print(f"toplam : {toplam}")
    print(f"ortalama : {ortalama:.2f}")
    print(f"en küçük : {min(sayilar)}")
    print(f"en büyük : {max(sayilar)}")

    cift_sayilar = list(filter(lambda x: x % 2 == 0, sayilar))
    tek_sayilar = list(filter(lambda x: x % 2 != 0, sayilar))

    kareler = list(map(lambda x: x ** 2,sayilar[:5]))
    print(f"\nilk 5 sayının karesi: {kareler}")

    ortalama_str = str(ortalama)
    ortlama_int = int(ortalama)

    print(f"\nortalama (string): '{ortalama_str}'")
    print(f"ortalama (int): {ortlama_int}")

    buyuk_sayilar = [x for x in sayilar if x > 50 and x < 75]
    print(f"n50-75 arası sayılar : {buyuk_sayilar}")

    buyuk_sayılar = []
    for x in sayilar:
        if x > 50 and x < 75:
            buyuk_sayilar.append(x)

    ortalamanin_ustunde = len([x for x in sayilar if x >= ortalama])
    ortalamanin_ustunde = len([x for x in sayilar if x < ortalama])

    print(f"\nortalamanın üstünde : {ortalamanin_ustunde} sayı")
    print(f"ortalamanın altında : {ortalamanin_ustunde} sayı")
    return sayilar
sonuc = sayisal_analiz(1,100)

print("\n ÖZEL HESAPLAMALAR")
kup_toplami = sum(map(lambda x: x ** 3,range(1,6)))
print(f"1-5 arası küplerin toplamı : {kup_toplami}")

ozel_sayilar = [x for x in range(1, 51) if x % 3 == 0 or x % 5 == 0]
print(f"3 veya 5'e bölünen sayılar (1,50): {ozel_sayilar}")
