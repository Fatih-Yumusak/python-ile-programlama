'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 29/11/2026
Açıklama: Çizim tahtası. Fareye basınca başlangıç noktası kaydedilir,
sürükledikçe son noktadan yeni noktaya çizgi çekilir. Üstte renk, kalınlık
ve Temizle, altta çizilen parça sayısı var.
'''

import tkinter as tk


class CizimTahtasi:
    # pencereyi ve bileşenleri kurar
    def __init__(self):
        self.p = tk.Tk()
        self.p.title("Çizim Tahtası")

        self.renk = tk.StringVar(value="black")
        self.kalinlik = tk.IntVar(value=3)
        self.parca = 0
        self.son_x = 0
        self.son_y = 0

        # üst çubuk (kendi içinde pack)
        ust = tk.Frame(self.p, padx=6, pady=4)
        ust.pack(fill="x")
        tk.Radiobutton(ust, text="Siyah", value="black", variable=self.renk).pack(side="left")
        tk.Radiobutton(ust, text="Kırmızı", value="red", variable=self.renk).pack(side="left")
        tk.Radiobutton(ust, text="Mavi", value="blue", variable=self.renk).pack(side="left")
        tk.Scale(ust, from_=1, to=10, orient="horizontal", length=90,
                 variable=self.kalinlik).pack(side="left", padx=8)
        tk.Button(ust, text="Temizle", command=self.temizle).pack(side="right")

        self.tuval = tk.Canvas(self.p, width=420, height=220, bg="white")
        self.tuval.pack(padx=6)
        self.bilgi = tk.Label(self.p, text="0 çizgi")
        self.bilgi.pack(pady=4)

        self.tuval.bind("<Button-1>", self.basla)
        self.tuval.bind("<B1-Motion>", self.ciz)

    # tıklanan noktayı başlangıç olarak kaydeder
    def basla(self, olay):
        self.son_x = olay.x
        self.son_y = olay.y

    # son noktadan yeni noktaya çizgi çeker
    def ciz(self, olay):
        self.tuval.create_line(self.son_x, self.son_y, olay.x, olay.y,
                               fill=self.renk.get(), width=self.kalinlik.get(),
                               capstyle="round")
        self.son_x = olay.x
        self.son_y = olay.y
        self.parca += 1
        self.bilgi.config(text=f"{self.parca} çizgi")

    # tuvali ve sayacı sıfırlar
    def temizle(self):
        self.tuval.delete("all")
        self.parca = 0
        self.bilgi.config(text="0 çizgi")


if __name__ == "__main__":
    CizimTahtasi().p.mainloop()
