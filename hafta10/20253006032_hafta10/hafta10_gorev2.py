'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 06/12/2026
Açıklama: Türkçe harf frekansı. 29 elemanlı sayaç listesiyle her harfin kaç
kez geçtiği sayılır; en az 3 kez geçenler yıldızlı histogram olarak yazılır,
ardından toplam harf sayısı ve en sık harf gösterilir.
'''

ALFABE = "abcçdefgğhıijklmnoöprsştuüvyz"
ESIK = 3            # histogramda gösterilecek en az tekrar
SATIR_BASINA = 4    # bir satıra yazılacak harf sayısı


def turkce_kucult(metin):
    '''Önce I -> ı, İ -> i çevirir, sonra lower ile küçültür.'''
    return metin.replace("I", "ı").replace("İ", "i").lower()


def harf_say(metin):
    '''Metindeki her harfin sayısını 29 elemanlı listede döndürür.'''
    sayac = [0] * len(ALFABE)
    for ch in turkce_kucult(metin):
        indeks = ALFABE.find(ch)
        if indeks != -1:        # harf değilse (boşluk, rakam...) atla
            sayac[indeks] += 1
    return sayac


def histogram(sayac):
    '''ESIK ve üstü sayılı harfleri "e: **** 4" biçiminde satırlara dizip döndürür.'''
    parcalar = [f"{ALFABE[i]}: {'*' * sayac[i]} {sayac[i]}"
                for i in range(len(ALFABE)) if sayac[i] >= ESIK]
    satirlar = []
    for i in range(0, len(parcalar), SATIR_BASINA):
        satirlar.append("".join(p.ljust(18) for p in parcalar[i:i + SATIR_BASINA]).rstrip())
    return satirlar


def en_sik(sayac):
    '''En sık geçen harfi ve sayısını (harf, sayı) olarak döndürür.'''
    en_buyuk = max(sayac)
    return ALFABE[sayac.index(en_buyuk)], en_buyuk


if __name__ == "__main__":
    metin = input("Metin: ")
    sayac = harf_say(metin)

    for satir in histogram(sayac):
        print(satir)
    harf, adet = en_sik(sayac)
    print(f"Toplam {sum(sayac)} harf · en sık: {harf} ({adet})")
