'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 06/12/2026
Açıklama: Kabarcık ve seçmeli sıralama elle yazılır. İkisi de listeyi yerinde
sıralar ve (karşılaştırma, takas) sayılarını döndürür. Üç liste için tablo
yazdırılır.
'''


def kabarcik_sirala(liste):
    '''Komşuları karşılaştırıp takas eder; takassız turda erken durur.'''
    karsilastirma = 0
    takas = 0
    n = len(liste)
    for tur in range(n - 1):
        takas_oldu = False
        # her turdan sonra en büyük eleman sona yerleşir, son tur kısa kalır
        for j in range(n - 1 - tur):
            karsilastirma += 1
            if liste[j] > liste[j + 1]:
                liste[j], liste[j + 1] = liste[j + 1], liste[j]
                takas += 1
                takas_oldu = True
        if not takas_oldu:      # hiç takas yoksa liste zaten sıralı
            break
    return karsilastirma, takas


def secmeli_sirala(liste):
    '''Her turda kalan kısmın en küçüğünü bulup başa koyar.'''
    karsilastirma = 0
    takas = 0
    n = len(liste)
    for i in range(n - 1):
        en_kucuk = i
        for j in range(i + 1, n):
            karsilastirma += 1
            if liste[j] < liste[en_kucuk]:
                en_kucuk = j
        if en_kucuk != i:       # sadece gerçekten farklı indeksler takas edilir
            liste[i], liste[en_kucuk] = liste[en_kucuk], liste[i]
            takas += 1
    return karsilastirma, takas


def tablo_satiri(liste):
    '''Listenin iki kopyasını ayrı ayrı sıralayıp tablo satırını döndürür.'''
    kopya1 = liste[:]
    kopya2 = liste[:]
    kab = kabarcik_sirala(kopya1)
    sec = secmeli_sirala(kopya2)
    # sonucu yalnızca kontrol amaçlı hazır sorted ile karşılaştırıyoruz
    assert kopya1 == sorted(liste) and kopya2 == sorted(liste)
    return f"{str(liste):<24}{str(kab):<26}{sec}"


if __name__ == "__main__":
    listeler = [[5, 2, 9, 1, 7, 3],
                [1, 2, 3, 4, 5, 6],
                [6, 5, 4, 3, 2, 1],
                [3, 8, 1, 8, 2, 7, 4]]      # farklı bir girdi (tekrarlı eleman)

    print(f"{'Liste':<24}{'Kabarcık (karş., takas)':<26}Seçmeli (karş., takas)")
    for liste in listeler:
        print(tablo_satiri(liste))
