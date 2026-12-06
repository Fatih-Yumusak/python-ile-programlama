'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 06/12/2026
Açıklama: Bonus. Eratosten kalburu ile 2-100 arasındaki asal sayılar bulunur.
'''

UST = 100


def kalbur(ust):
    '''[True] * (ust+1) listesiyle başlar, her asalın katlarını False yapar.'''
    asal_mi = [True] * (ust + 1)
    asal_mi[0] = asal_mi[1] = False
    p = 2
    while p * p <= ust:
        if asal_mi[p]:
            # p'nin p*p'den küçük katları daha önce işaretlendi
            for kat in range(p * p, ust + 1, p):
                asal_mi[kat] = False
        p += 1
    return [i for i in range(ust + 1) if asal_mi[i]]


if __name__ == "__main__":
    asallar = kalbur(UST)
    print(f"2-{UST} arası {len(asallar)} asal sayı:")
    print(asallar)
