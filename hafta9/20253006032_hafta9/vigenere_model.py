'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 29/11/2026
Açıklama: Hafta 8'deki vigenere fonksiyonu, Görev 3'te import edilmek için
ayrı modüle alındı.
'''

KUCUK = "abcdefghijklmnopqrstuvwxyz"
BUYUK = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def vigenere(metin, anahtar, yon=1):
    '''Metni şifreler (yon=1) ya da çözer (yon=-1).'''
    anahtar = anahtar.lower()
    sonuc = ""
    j = 0    # anahtar sayacı, sadece harflerde ilerliyor
    for harf in metin:
        kayma = KUCUK.find(anahtar[j % len(anahtar)]) * yon
        if KUCUK.find(harf) != -1:
            sonuc += KUCUK[(KUCUK.find(harf) + kayma) % 26]
            j += 1
        elif BUYUK.find(harf) != -1:
            sonuc += BUYUK[(BUYUK.find(harf) + kayma) % 26]
            j += 1
        else:
            sonuc += harf
    return sonuc
