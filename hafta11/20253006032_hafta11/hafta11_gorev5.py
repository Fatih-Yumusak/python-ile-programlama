'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 13/12/2026
Açıklama: Conway'in Hayat Oyunu. 8 × 8 tahtada 0 ölü, 1 canlı hücredir;
kenarlar sarılmaz. Her nesil yeni bir matris olarak üretilir, eski tahta
değişmez. Planörün 4 nesil sonra bir sağ alta kaydığı gösterilir.
'''

BOYUT = 8


def bos_tahta(n):
    '''n × n sıfırlardan oluşan tahtayı kavramayla oluşturur.'''
    return [[0] * n for _ in range(n)]


def komsu_say(t, i, j):
    '''(i, j) hücresinin 8 komşusundan kaçının canlı olduğunu döndürür.'''
    sayac = 0
    for di in [-1, 0, 1]:
        for dj in [-1, 0, 1]:
            if di == 0 and dj == 0:     # hücrenin kendisi sayılmaz
                continue
            a, b = i + di, j + dj
            # kenarlar sarılmadığı için tahta dışı komşular atlanır
            if 0 <= a < len(t) and 0 <= b < len(t[a]):
                sayac += t[a][b]
    return sayac


def sonraki_nesil(t):
    '''Kurallara göre yeni bir tahta döndürür; t'ye dokunmaz.'''
    yeni = bos_tahta(len(t))
    for i in range(len(t)):
        for j in range(len(t[i])):
            k = komsu_say(t, i, j)
            if t[i][j] == 1 and (k == 2 or k == 3):
                yeni[i][j] = 1          # canlı hücre yaşamaya devam eder
            elif t[i][j] == 0 and k == 3:
                yeni[i][j] = 1          # ölü hücre canlanır
    return yeni


def ciz(t):
    '''Tahtayı canlı ■, ölü · olacak şekilde yazar.'''
    for satir in t:
        print(" ".join("■" if x == 1 else "·" for x in satir))


def canlilar(t):
    '''Canlı hücrelerin konumlarını (satır, sütun) sırasıyla döndürür.'''
    return [(i, j) for i in range(len(t)) for j in range(len(t[i])) if t[i][j] == 1]


def tahta_kur(n, hucreler):
    '''Verilen hücreleri canlı yaparak n × n tahta döndürür.'''
    t = bos_tahta(n)
    for i, j in hucreler:
        t[i][j] = 1
    return t


if __name__ == "__main__":
    tahta = tahta_kur(BOYUT, [(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)])
    baslangic = [s[:] for s in tahta]       # derin kopya, sonda karşılaştırmak için

    t = tahta
    for nesil in range(5):
        print(f"Nesil {nesil}:  {canlilar(t)}")
        ciz(t)
        print()
        t = sonraki_nesil(t)

    # 4. nesildeki canlılar başlangıcın bir sağ altı olmalı
    t4 = tahta
    for _ in range(4):
        t4 = sonraki_nesil(t4)
    kaymis = [(i + 1, j + 1) for i, j in canlilar(tahta)]
    print("4 nesil sonra bir sağ alta kaydı mı?", canlilar(t4) == kaymis)
    print("Başlangıç tahtası değişmedi mi?", tahta == baslangic)

    # farklı boyut: 5 × 5 tahtada yanıp sönen (blinker), 2 nesilde bir tekrar eder
    yanip = tahta_kur(5, [(2, 1), (2, 2), (2, 3)])
    print("\n5 × 5 yanıp sönen:")
    ciz(yanip)
    print()
    ciz(sonraki_nesil(yanip))
    print("2 nesil sonra aynı mı?", sonraki_nesil(sonraki_nesil(yanip)) == yanip)
