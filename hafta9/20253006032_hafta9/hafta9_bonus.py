'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 29/11/2026
Açıklama: Bonus - kesir hesap makinesi. İki kesir girilir, +, −, ×, ÷
butonlarıyla sonuç sade kesir olarak gösterilir. Payda 0 ise hata verir.
'''

import tkinter as tk
from tkinter import messagebox
from kesir_model import Kesir


class KesirHesapMakinesi:
    # pencereyi ve bileşenleri kurar
    def __init__(self):
        self.p = tk.Tk()
        self.p.title("Kesir Hesap Makinesi")

        self.pay1 = tk.StringVar(value="3")
        self.payda1 = tk.StringVar(value="4")
        self.pay2 = tk.StringVar(value="1")
        self.payda2 = tk.StringVar(value="6")
        self.sonuc = tk.StringVar()

        tk.Label(self.p, text="Pay").grid(row=0, column=1)
        tk.Label(self.p, text="Payda").grid(row=0, column=2)
        tk.Label(self.p, text="1. kesir").grid(row=1, column=0, sticky="w", padx=6)
        tk.Entry(self.p, textvariable=self.pay1, width=6, justify="right").grid(row=1, column=1, padx=3)
        tk.Entry(self.p, textvariable=self.payda1, width=6, justify="right").grid(row=1, column=2, padx=3)
        tk.Label(self.p, text="2. kesir").grid(row=2, column=0, sticky="w", padx=6)
        tk.Entry(self.p, textvariable=self.pay2, width=6, justify="right").grid(row=2, column=1, padx=3)
        tk.Entry(self.p, textvariable=self.payda2, width=6, justify="right").grid(row=2, column=2, padx=3)

        butonlar = tk.Frame(self.p)
        butonlar.grid(row=3, column=0, columnspan=3, pady=6)
        tk.Button(butonlar, text="+", width=3, command=self.topla).pack(side="left", padx=2)
        tk.Button(butonlar, text="−", width=3, command=self.cikar).pack(side="left", padx=2)
        tk.Button(butonlar, text="×", width=3, command=self.carp).pack(side="left", padx=2)
        tk.Button(butonlar, text="÷", width=3, command=self.bol).pack(side="left", padx=2)

        tk.Label(self.p, textvariable=self.sonuc, fg="navy",
                 font=("Arial", 14)).grid(row=4, column=0, columnspan=3, pady=6)

    # entry'lerden iki kesri okur, hata varsa None döner
    def kesirleri_al(self):
        try:
            a = Kesir(int(self.pay1.get()), int(self.payda1.get()))
            b = Kesir(int(self.pay2.get()), int(self.payda2.get()))
        except ValueError:
            messagebox.showerror("Hata", "Pay ve paydaya tam sayı girin.")
            return None
        except ZeroDivisionError:
            messagebox.showerror("Hata", "Payda 0 olamaz.")
            return None
        return a, b

    # sonucu "a işlem b = sonuç" biçiminde yazar
    def yaz(self, a, isaret, b, s):
        self.sonuc.set(f"{a} {isaret} {b} = {s}")

    # + butonu
    def topla(self):
        k = self.kesirleri_al()
        if k:
            self.yaz(k[0], "+", k[1], k[0] + k[1])

    # − butonu
    def cikar(self):
        k = self.kesirleri_al()
        if k:
            self.yaz(k[0], "−", k[1], k[0] - k[1])

    # × butonu
    def carp(self):
        k = self.kesirleri_al()
        if k:
            self.yaz(k[0], "×", k[1], k[0] * k[1])

    # bölmede ikinci kesir 0 ise payda 0 olur, onu da yakalıyoruz
    def bol(self):
        k = self.kesirleri_al()
        if k:
            if k[1].pay == 0:
                messagebox.showerror("Hata", "Sıfıra bölünemez.")
                return
            self.yaz(k[0], "÷", k[1], k[0] / k[1])


if __name__ == "__main__":
    KesirHesapMakinesi().p.mainloop()
