'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 06/12/2026
Açıklama: Not istatistiği. Tek satırda girilen notların ortalama, medyan,
mod ve aralığı hesaplanır; ortalamanın üstündeki notlar kavramayla bulunur.
Orijinal liste hiçbir fonksiyonda değiştirilmez.
'''


def ortalama(notlar):
    '''Notların aritmetik ortalamasını döndürür.'''
    return sum(notlar) / len(notlar)


def medyan(notlar):
    '''Sıralı kopyanın ortasını döndürür; çift sayıda elemanda iki ortadakinin ortalaması.'''
    sirali = notlar[:]          # dilimle kopya alıyoruz, orijinal bozulmasın
    sirali.sort()
    n = len(sirali)
    orta = n // 2
    if n % 2 == 1:
        return sirali[orta]
    return (sirali[orta - 1] + sirali[orta]) / 2


def mod(notlar):
    '''En çok tekrar eden notu count ile bulup döndürür (eşitlikte ilk görülen).'''
    en_cok = notlar[0]
    for n in notlar:
        if notlar.count(n) > notlar.count(en_cok):
            en_cok = n
    return en_cok


def aralik(notlar):
    '''En büyük ile en küçük not arasındaki farkı döndürür.'''
    return max(notlar) - min(notlar)


def ortalama_ustu(notlar):
    '''Ortalamanın üstündeki notları kavramayla, sırası bozulmadan döndürür.'''
    ort = ortalama(notlar)
    return [n for n in notlar if n > ort]


if __name__ == "__main__":
    notlar = [int(t) for t in input("Notlar: ").split()]
    yedek = notlar[:]           # sonda orijinalin korunduğunu kontrol etmek için

    print(f"n={len(notlar)}  ortalama={ortalama(notlar):.2f}  "
          f"medyan={medyan(notlar)}  mod={mod(notlar)}  aralık={aralik(notlar)}")
    print("Ortalamanın üstü:", ortalama_ustu(notlar))
    print("Orijinal liste korundu mu?", notlar == yedek)
