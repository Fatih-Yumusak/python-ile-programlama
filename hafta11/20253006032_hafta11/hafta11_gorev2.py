'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 13/12/2026
Açıklama: Genel matris çarpımı. r × n ile n × c matrisler çarpılıp r × c
sonuç matrisi döndürülür, boyutlar uyuşmazsa None döner. n × n birim matris
oluşturulur ve A × I = A olduğu gösterilir.
'''


def carp(A, B):
    '''C[i][j] = Σ A[i][k]·B[k][j]; A'nın sütun sayısı B'nin satır sayısı değilse None.'''
    r = len(A)
    n = len(A[0])
    c = len(B[0])
    if n != len(B):
        return None
    C = [[0] * c for _ in range(r)]
    for i in range(r):              # i: A'nın satırı
        for j in range(c):          # j: B'nin sütunu
            for k in range(n):      # k: ortak boyut
                C[i][j] += A[i][k] * B[k][j]
    return C


def birim(n):
    '''Köşegeni 1, geri kalanı 0 olan n × n birim matrisi döndürür.'''
    I = [[0] * n for _ in range(n)]
    for i in range(n):
        I[i][i] = 1
    return I


def boyut(m):
    '''Matrisin boyutunu "r × c" şeklinde yazı olarak döndürür.'''
    return f"{len(m)} × {len(m[0])}"


if __name__ == "__main__":
    A = [[1, 2, 3], [4, 5, 6]]
    B = [[7, 8], [9, 10], [11, 12]]

    print(f"A ({boyut(A)}) =", A)
    print(f"B ({boyut(B)}) =", B)
    print("carp(A, B) →", carp(A, B))
    print("carp(A, A) →", carp(A, A))
    print("birim(3) →", birim(3))
    print("carp(A, birim(3)) == A →", carp(A, birim(3)) == A)

    # farklı boyutlar: 1 × 3 ile 3 × 1 çarpılınca 1 × 1, ters sırada 3 × 3 çıkar
    satir = [[2, 0, -1]]
    sutun = [[3], [4], [5]]
    print("\ncarp(satir, sutun) →", carp(satir, sutun))
    print("carp(sutun, satir) →", carp(sutun, satir))
    print("carp(birim(2), [[5, 6], [7, 8]]) →", carp(birim(2), [[5, 6], [7, 8]]))
