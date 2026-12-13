'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 13/12/2026
Açıklama: Sihirli kare. sihirli_mi fonksiyonu 1..n² sayılarının her birinin
tam bir kez geçtiğini ve tüm satır, sütun ve iki köşegen toplamının sihirli
sabite eşit olduğunu kontrol eder. Tek n için Siyam yöntemiyle kare üretilir.
'''


def sihirli_sabit(n):
    '''M = n(n² + 1) / 2 değerini döndürür.'''
    return n * (n * n + 1) // 2


def sayilar_tam_mi(m):
    '''1..n² arasındaki her sayının tam bir kez geçip geçmediğini döndürür.'''
    n = len(m)
    goruldu = [False] * (n * n + 1)     # indeks = sayı, 0. eleman kullanılmıyor
    for satir in m:
        for x in satir:
            if x < 1 or x > n * n or goruldu[x]:
                return False
            goruldu[x] = True
    return True


def sihirli_mi(m):
    '''n × n matris sihirli kare ise True, değilse False döndürür.'''
    n = len(m)
    for satir in m:                     # kare değilse baştan elenir
        if len(satir) != n:
            return False
    if not sayilar_tam_mi(m):
        return False

    hatlar = [satir for satir in m]                                     # n satır
    hatlar += [[m[i][j] for i in range(n)] for j in range(n)]           # n sütun
    hatlar += [[m[i][i] for i in range(n)],                             # köşegen
               [m[i][n - 1 - i] for i in range(n)]]                     # ters köşegen
    M = sihirli_sabit(n)
    for h in hatlar:
        if sum(h) != M:
            return False
    return True


def siyam(n):
    '''Tek n için Siyam yöntemiyle sihirli kare üretip döndürür.'''
    kare = [[0] * n for _ in range(n)]
    i, j = 0, n // 2                    # 1 ilk satırın ortasına
    for sayi in range(1, n * n + 1):
        kare[i][j] = sayi
        yeni_i = (i - 1) % n            # bir yukarı (taşarsa en alta)
        yeni_j = (j + 1) % n            # bir sağa (taşarsa en sola)
        if kare[yeni_i][yeni_j] != 0:   # hücre doluysa bir alta yazılır
            yeni_i, yeni_j = (i + 1) % n, j
        i, j = yeni_i, yeni_j
    return kare


def yazdir(m):
    '''Kareyi her sayı 4 karakterlik alanda olacak şekilde yazar.'''
    for satir in m:
        print("".join(f"{x:4}" for x in satir))


if __name__ == "__main__":
    ornek = [[2, 7, 6], [9, 5, 1], [4, 3, 8]]
    print("sihirli_mi([[2, 7, 6], [9, 5, 1], [4, 3, 8]]) →", sihirli_mi(ornek))

    # toplamları tutan ama 5 iki kez geçen kare: sayı kontrolüne takılmalı
    print("sihirli_mi([[5, 5, 5], [5, 5, 5], [5, 5, 5]]) →",
          sihirli_mi([[5, 5, 5], [5, 5, 5], [5, 5, 5]]))
    # iki hücre yer değiştirince toplamlar bozulur
    print("sihirli_mi([[7, 2, 6], [9, 5, 1], [4, 3, 8]]) →",
          sihirli_mi([[7, 2, 6], [9, 5, 1], [4, 3, 8]]))

    for n in [3, 5, 7]:
        kare = siyam(n)
        print(f"\nsiyam({n}), sihirli sabit {sihirli_sabit(n)}:")
        yazdir(kare)
        print("sihirli_mi →", sihirli_mi(kare))
