'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 13/12/2026
Açıklama: Bonus - Tkinter ile XOX. Tahta 3 × 3 iki boyutlu listede tutulur,
her tıklamada sıra X ile O arasında değişir. 8 hat (3 satır, 3 sütun,
2 köşegen) kontrol edilip kazanan ya da beraberlik messagebox ile duyurulur.
'''

import tkinter as tk
from tkinter import messagebox


def kazanan(t):
    '''8 hattı tek listede toplar, üçü aynı olan hat varsa o işareti döndürür.'''
    n = len(t)
    hatlar = [satir for satir in t]                                 # 3 satır
    hatlar += [[t[r][c] for r in range(n)] for c in range(n)]       # 3 sütun
    hatlar += [[t[i][i] for i in range(n)],                         # köşegen
               [t[i][n - 1 - i] for i in range(n)]]                 # ters köşegen
    for h in hatlar:
        if h[0] != " " and h.count(h[0]) == n:
            return h[0]
    return None


def dolu_mu(t):
    '''Tahtada boş hücre kalmadıysa True döndürür.'''
    return all(" " not in satir for satir in t)


class XOX:
    # pencereyi, tahtayı ve 9 düğmeyi kurar
    def __init__(self):
        self.p = tk.Tk()
        self.p.title("XOX")
        self.durum = tk.StringVar()
        self.dugmeler = [[None] * 3 for _ in range(3)]
        for i in range(3):
            for j in range(3):
                # lambda'da i=i, j=j yazmazsak hepsi son değeri alır
                d = tk.Button(self.p, text=" ", width=4, height=2, font=("Arial", 24),
                              command=lambda i=i, j=j: self.tikla(i, j))
                d.grid(row=i, column=j)
                self.dugmeler[i][j] = d
        tk.Label(self.p, textvariable=self.durum,
                 font=("Arial", 12)).grid(row=3, column=0, columnspan=3, pady=6)
        self.yeni_oyun()

    # tahtayı boşaltıp X ile başlatır
    def yeni_oyun(self):
        self.tahta = [[" "] * 3 for _ in range(3)]
        self.sira = "X"
        for satir in self.dugmeler:
            for d in satir:
                d.config(text=" ")
        self.durum.set("Sıra: X")

    # tıklanan hücreye işaret koyar, oyun bitti mi bakar, sırayı değiştirir
    def tikla(self, i, j):
        if self.tahta[i][j] != " ":
            return                          # dolu hücreye tıklanırsa bir şey olmaz
        self.tahta[i][j] = self.sira
        self.dugmeler[i][j].config(text=self.sira)

        k = kazanan(self.tahta)
        if k is not None:
            messagebox.showinfo("Oyun bitti", f"{k} kazandı!")
            self.yeni_oyun()
        elif dolu_mu(self.tahta):
            messagebox.showinfo("Oyun bitti", "Berabere!")
            self.yeni_oyun()
        else:
            self.sira = "O" if self.sira == "X" else "X"
            self.durum.set(f"Sıra: {self.sira}")

    def calistir(self):
        self.p.mainloop()


if __name__ == "__main__":
    XOX().calistir()
