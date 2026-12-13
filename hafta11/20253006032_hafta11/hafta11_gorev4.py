'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 13/12/2026
Açıklama: Sinema salonu. 5 sıra (A-E) × 8 koltuk "." (boş) ve "X" (dolu)
değerleriyle iki boyutlu listede tutulur. Menüden koltuk ayırma, iptal,
salon planı, doluluk oranı ve en boş sıra işlemleri yapılır.
'''

SIRALAR = "ABCDE"
KOLTUK = 8


def salon_olustur(sira, koltuk):
    '''Tamamı boş sira × koltuk salon matrisini kavramayla oluşturur.'''
    return [["."] * koltuk for _ in range(sira)]


def kod_coz(kod):
    '''"C4" gibi kodu [satır, sütun] indekslerine çevirir; geçersizse None.'''
    kod = kod.strip().upper()
    if len(kod) < 2:
        return None
    satir = SIRALAR.find(kod[0])
    numara = kod[1:]
    if satir == -1 or not numara.isdigit():
        return None
    sutun = int(numara) - 1
    if sutun < 0 or sutun >= KOLTUK:
        return None
    return [satir, sutun]


def ayir(salon, kod):
    '''Koltuğu doldurur (salonu değiştirir) ve kullanıcıya gösterilecek mesajı döndürür.'''
    konum = kod_coz(kod)
    if konum is None:
        return "Geçersiz koltuk"
    i, j = konum
    ad = SIRALAR[i] + str(j + 1)
    if salon[i][j] == "X":
        return f"{ad} dolu"
    salon[i][j] = "X"
    return f"{ad} ayrıldı"


def iptal(salon, kod):
    '''Dolu koltuğu boşaltır (salonu değiştirir) ve mesaj döndürür.'''
    konum = kod_coz(kod)
    if konum is None:
        return "Geçersiz koltuk"
    i, j = konum
    ad = SIRALAR[i] + str(j + 1)
    if salon[i][j] == ".":
        return f"{ad} zaten boş"
    salon[i][j] = "."
    return f"{ad} iptal edildi"


def plan_yazdir(salon):
    '''Salonu üstte koltuk numaraları, solda sıra harfleriyle yazar.'''
    print("   " + " ".join(str(j + 1) for j in range(len(salon[0]))))
    for i in range(len(salon)):
        print(SIRALAR[i] + "  " + " ".join(salon[i]))


def dolu_sayisi(salon):
    '''Salondaki toplam dolu koltuk sayısını döndürür.'''
    return sum(satir.count("X") for satir in salon)


def doluluk(salon):
    '''Doluluk bilgisini "4/40 = %10.0" biçiminde döndürür.'''
    toplam = len(salon) * len(salon[0])
    dolu = dolu_sayisi(salon)
    return f"{dolu}/{toplam} = %{dolu / toplam * 100:.1f}"


def en_bos_sira(salon):
    '''Boş koltuğu en çok olan sıranın harfini döndürür (eşitlikte ilk sıra).'''
    en_iyi = 0
    for i in range(1, len(salon)):
        if salon[i].count(".") > salon[en_iyi].count("."):
            en_iyi = i
    return SIRALAR[en_iyi]


def menu():
    '''Kullanıcı 0 girene kadar menüyü döndürür.'''
    salon = salon_olustur(len(SIRALAR), KOLTUK)
    while True:
        print("\n1) Koltuk ayır  2) İptal  3) Salon planı  4) Doluluk  0) Çıkış")
        secim = input("Seçim: ").strip()
        if secim == "1":
            print(ayir(salon, input("Koltuk kodu: ")))
        elif secim == "2":
            print(iptal(salon, input("Koltuk kodu: ")))
        elif secim == "3":
            plan_yazdir(salon)
        elif secim == "4":
            print(f"Doluluk: {doluluk(salon)}   En boş sıra: {en_bos_sira(salon)}")
        elif secim == "0":
            print("Güle güle!")
            break
        else:
            print("Hatalı seçim")


if __name__ == "__main__":
    menu()
