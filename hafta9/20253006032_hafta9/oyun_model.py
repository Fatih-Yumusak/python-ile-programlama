'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 29/11/2026
Açıklama: Hedefi Vur oyununun modeli. Puanı, kalan süreyi ve hedefin
yerini tutar. Tkinter kullanmıyor, pencere Görev 5'te.
'''

import math
import random


class Oyun:
    # alan boyutu, hedef yarıçapı ve süre ile oyunu başlatır
    def __init__(self, genislik=400, yukseklik=300, r=20, sure=30):
        self.genislik = genislik
        self.yukseklik = yukseklik
        self.r = r
        self.puan = 0
        self.kalan = sure
        self.x = 0
        self.y = 0
        self.yeni_konum()

    # hedefi alanın içinde rastgele bir yere koyar
    def yeni_konum(self):
        self.x = random.randint(self.r, self.genislik - self.r)
        self.y = random.randint(self.r, self.yukseklik - self.r)

    # tıklama dairenin içinde mi
    def isabet_mi(self, x, y):
        return math.hypot(x - self.x, y - self.y) <= self.r

    # isabet olursa puanı artırıp hedefi taşır
    def tikla(self, x, y):
        if self.bitti_mi() or not self.isabet_mi(x, y):
            return False
        self.puan += 1
        self.yeni_konum()
        return True

    # bir saniye geçti, süre azalır
    def saniye_gecti(self):
        if self.kalan > 0:
            self.kalan -= 1

    # süre doldu mu
    def bitti_mi(self):
        return self.kalan == 0
