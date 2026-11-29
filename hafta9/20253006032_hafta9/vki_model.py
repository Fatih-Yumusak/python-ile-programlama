'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 29/11/2026
Açıklama: VKI sınıfı (model). Tkinter kullanmaz, Görev 2'de pencereden çağrılıyor.
'''


class VKI:
    # kilo (kg) ve boy (cm) alınır
    def __init__(self, kilo, boy_cm):
        self.kilo = kilo
        self.boy = boy_cm / 100

    # vücut kitle indeksini hesaplar
    def deger(self):
        return self.kilo / self.boy ** 2

    # değere göre durumu döndürür
    def durum(self):
        v = self.deger()
        if v < 18.5:
            return "Zayıf"
        elif v < 25:
            return "Normal"
        elif v < 30:
            return "Fazla kilolu"
        return "Obez"
