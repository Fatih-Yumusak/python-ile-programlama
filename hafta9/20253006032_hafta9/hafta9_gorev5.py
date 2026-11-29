'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 29/11/2026
Açıklama: Hedefi Vur oyunu. Oyun kuralları oyun_model.py'deki Oyun sınıfında,
bu dosya sadece pencere. after(1000) ile her saniye süre azalıyor ve hedef
yer değiştiriyor, süre bitince puan showinfo ile gösteriliyor.
'''

import tkinter as tk
from tkinter import messagebox
from oyun_model import Oyun


class HedefPenceresi:
    # pencereyi kurar, hedefi çizer ve zamanlayıcıyı başlatır
    def __init__(self):
        self.oyun = Oyun()
        self.p = tk.Tk()
        self.p.title("Hedefi Vur")

        self.bilgi = tk.Label(self.p, text="")
        self.bilgi.pack(pady=4)
        self.tuval = tk.Canvas(self.p, width=self.oyun.genislik,
                               height=self.oyun.yukseklik, bg="white")
        self.tuval.pack(padx=6, pady=(0, 6))

        self.hedef = self.tuval.create_oval(0, 0, 0, 0, fill="#f2a93b")
        self.tuval.bind("<Button-1>", self.tikla)

        self.guncelle()
        self.p.after(1000, self.saniye)

    # hedefin yerini ve üstteki yazıyı yeniler
    def guncelle(self):
        o = self.oyun
        self.tuval.coords(self.hedef, o.x - o.r, o.y - o.r, o.x + o.r, o.y + o.r)
        self.bilgi.config(text=f"Puan: {o.puan}   Süre: {o.kalan} sn")

    # tuvale tıklanınca modele sorar
    def tikla(self, olay):
        if self.oyun.tikla(olay.x, olay.y):
            self.guncelle()

    # her saniye çalışır, süre bitince durur
    def saniye(self):
        self.oyun.saniye_gecti()
        if self.oyun.bitti_mi():
            self.guncelle()
            messagebox.showinfo("Süre bitti", f"Puanınız: {self.oyun.puan}")
            return    # after tekrar çağrılmıyor, zamanlayıcı duruyor
        self.oyun.yeni_konum()
        self.guncelle()
        self.p.after(1000, self.saniye)


if __name__ == "__main__":
    HedefPenceresi().p.mainloop()
