'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 13/12/2026
Açıklama: Matris araçları. Matris hizalı yazdırılır; satır toplamları,
sütun toplamları ve en büyük değer ile bu değerin tüm konumları bulunur.
Boyutlar her zaman len ile alındığı için dikdörtgen matrislerde de çalışır.
'''


def yazdir(m):
    '''Matrisi her sayı 3 karakterlik alana sığacak şekilde hizalı yazar.'''
    for satir in m:
        print("".join(f"{x:3}" for x in satir))


def satir_toplamlari(m):
    '''Her satırın toplamını liste olarak döndürür.'''
    return [sum(satir) for satir in m]


def sutun_toplamlari(m):
    '''Her sütunun toplamını döndürür (i değişir, j sabit kalır).'''
    satir_sayisi = len(m)
    sutun_sayisi = len(m[0])
    return [sum(m[i][j] for i in range(satir_sayisi)) for j in range(sutun_sayisi)]


def en_buyuk(m):
    '''En büyük değeri ve geçtiği tüm konumları [[satır, sütun], ...] döndürür.'''
    enb = m[0][0]
    konumlar = []
    for i in range(len(m)):
        for j in range(len(m[i])):
            if m[i][j] > enb:
                enb = m[i][j]
                konumlar = [[i, j]]         # daha büyüğü bulundu, eski konumlar silinir
            elif m[i][j] == enb:
                konumlar.append([i, j])
    return enb, konumlar


def rapor(m):
    '''Matrisi yazdırıp tüm sonuçları tek seferde gösterir.'''
    yazdir(m)
    deger, konumlar = en_buyuk(m)
    print(f"Satırlar: {satir_toplamlari(m)}   Sütunlar: {sutun_toplamlari(m)}   "
          f"En büyük: {deger} → {konumlar}")


if __name__ == "__main__":
    M = [[3, 8, 1, 5],
         [7, 2, 9, 4],
         [4, 6, 5, 0]]
    print(f"{len(M)} × {len(M[0])} matris:")
    rapor(M)

    # farklı boyut: 4 × 2, en büyük değer iki yerde
    N = [[12, 5],
         [3, 12],
         [7, 1],
         [0, 9]]
    print(f"\n{len(N)} × {len(N[0])} matris:")
    rapor(N)
