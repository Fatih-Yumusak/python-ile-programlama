'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 06/12/2026
Açıklama: Sayısal Loto simülasyonu. Kendi kuponumuzla 10 000 çekiliş yapılır,
0-6 isabet sayıları 7 elemanlı sayaç listesinde tutulur ve teorik
olasılıklardan hesaplanan beklenen değerlerle karşılaştırılır.
'''

import random
from math import comb

CEKILIS_SAYISI = 10_000


def kupon():
    '''1-49 arasından tekrarsız 6 sayı seçip sıralı liste döndürür.'''
    sayilar = []
    while len(sayilar) < 6:
        s = random.randint(1, 49)
        if s not in sayilar:
            sayilar.append(s)
    sayilar.sort()
    return sayilar


def isabet(benim, cekilis):
    '''Kupondaki sayılardan kaçının çekilişte çıktığını döndürür.'''
    return len([s for s in benim if s in cekilis])


def simulasyon(benim, adet):
    '''adet kadar çekiliş yapar, 0-6 isabet sayaç listesini döndürür.'''
    sayac = [0] * 7
    for _ in range(adet):
        sayac[isabet(benim, kupon())] += 1
    return sayac


def teorik_olasilik(k):
    '''P(k) = C(6,k)·C(43,6-k) / C(49,6) değerini döndürür.'''
    return comb(6, k) * comb(43, 6 - k) / comb(49, 6)


if __name__ == "__main__":
    benim = kupon()
    print("Kuponum:", benim)
    sayac = simulasyon(benim, CEKILIS_SAYISI)

    print(f"\n{'İsabet':<8}{'Gözlenen':>10}{'Beklenen':>11}{'P(k)':>14}")
    for k in range(7):
        p = teorik_olasilik(k)
        print(f"{k:<8}{sayac[k]:>10}{p * CEKILIS_SAYISI:>11.1f}{p:>14.8f}")
    print(f"{'Toplam':<8}{sum(sayac):>10}")
    print("\nC(49,6) =", f"{comb(49, 6):,}".replace(",", " "))
    print("Yorum: Gözlenen değerler beklenene yakın; 10 000 çekilişte 5 ve 6 "
          "isabetin beklenen sayısı 1'in altında olduğu için genelde hiç görülmez.")
