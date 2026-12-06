'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 06/12/2026
Açıklama: Arama yarışması. Doğrusal ve ikili arama elle yazılır; ikisi de
(indeks, adım_sayısı) döndürür. 100 000 elemanlı sıralı listede 20 eleman ve
listede olmayan -5 aranıp adım sayıları karşılaştırılır.
'''

import random


def lineer_ara(liste, hedef):
    '''Baştan sona tek tek bakar; (indeks, adım) döndürür, yoksa indeks -1.'''
    adim = 0
    for i in range(len(liste)):
        adim += 1
        if liste[i] == hedef:
            return i, adim
    return -1, adim


def ikili_ara(liste, hedef):
    '''Sıralı listede her adımda aralığı yarıya indirir; (indeks, adım) döndürür.'''
    alt, ust = 0, len(liste) - 1
    adim = 0
    while alt <= ust:
        adim += 1
        orta = (alt + ust) // 2
        if liste[orta] == hedef:
            return orta, adim
        if liste[orta] < hedef:
            alt = orta + 1
        else:
            ust = orta - 1
    return -1, adim


def liste_olustur():
    '''Tohumlu, 1-1 000 000 arası 100 000 farklı sayıdan sıralı liste döndürür.'''
    random.seed(2026)
    return sorted(random.sample(range(1, 1_000_001), 100_000))


def yaris(liste, hedefler):
    '''Hedefleri iki yöntemle arar, ortalama adım sayılarını döndürür.'''
    lineer_toplam = 0
    ikili_toplam = 0
    for hedef in hedefler:
        i1, a1 = lineer_ara(liste, hedef)
        i2, a2 = ikili_ara(liste, hedef)
        # iki yöntem de aynı indeksi bulmalı
        assert i1 == i2 and liste[i1] == hedef
        lineer_toplam += a1
        ikili_toplam += a2
    return lineer_toplam / len(hedefler), ikili_toplam / len(hedefler)


if __name__ == "__main__":
    liste = liste_olustur()
    hedefler = [liste[i] for i in range(0, len(liste), 5000)]   # 20 eleman

    lin_ort, iki_ort = yaris(liste, hedefler)
    print(f"Ortalama adım ({len(hedefler)} arama) → doğrusal: {lin_ort:<9} ikili: {iki_ort}")

    _, lin_yok = lineer_ara(liste, -5)
    _, iki_yok = ikili_ara(liste, -5)
    print(f"Olmayan eleman (-5)      → doğrusal: {lin_yok:<9} ikili: {iki_yok}")

    print("\nYorum: Doğrusal arama elemanın konumuna göre ortalama n/2, olmayan "
          "elemanda n adım atarken ikili arama her adımda aralığı yarıladığı için "
          "en fazla ⌈log2 n⌉ ≈ 17 adımda biter; bu yüzden sıralı büyük listelerde "
          "ikili arama binlerce kat hızlıdır.")
