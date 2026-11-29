'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 29/11/2026
Açıklama: Sıcaklık dönüştürücü. Entry'ye yazılan değer °C -> °F ya da
°F -> °C çevrilir, sonuç Label'da iki ondalıkla gösterilir.
Hesap kısmı ayrı bir sınıfta (model), pencere sadece gösteriyor.
'''

import tkinter as tk
from tkinter import messagebox


class Sicaklik:
    # santigratı fahrenhayta çevirir
    def c_den_f(self, c):
        return c * 9 / 5 + 32

    # fahrenhaytı santigrata çevirir
    def f_den_c(self, f):
        return (f - 32) * 5 / 9


class SicaklikPenceresi:
    # pencereyi ve bileşenleri kurar
    def __init__(self):
        self.model = Sicaklik()
        self.p = tk.Tk()
        self.p.title("Sıcaklık")

        self.deger = tk.StringVar()
        self.sonuc = tk.StringVar()

        tk.Entry(self.p, textvariable=self.deger, width=14,
                 justify="right").grid(row=0, column=0, columnspan=2, pady=6)
        tk.Button(self.p, text="°C → °F", width=8,
                  command=self.c_den_f).grid(row=1, column=0, padx=4)
        tk.Button(self.p, text="°F → °C", width=8,
                  command=self.f_den_c).grid(row=1, column=1, padx=4)
        tk.Label(self.p, textvariable=self.sonuc, fg="navy").grid(
            row=2, column=0, columnspan=2, pady=6)

    # entry'deki metni sayıya çevirir, sayı değilse hata gösterir
    def sayi_al(self):
        try:
            return float(self.deger.get())
        except ValueError:
            messagebox.showerror("Hata", "Lütfen bir sayı girin.")
            return None

    # °C -> °F butonu
    def c_den_f(self):
        c = self.sayi_al()
        if c is not None:
            self.sonuc.set(f"{c:.2f} °C = {self.model.c_den_f(c):.2f} °F")

    # °F -> °C butonu
    def f_den_c(self):
        f = self.sayi_al()
        if f is not None:
            self.sonuc.set(f"{f:.2f} °F = {self.model.f_den_c(f):.2f} °C")


if __name__ == "__main__":
    SicaklikPenceresi().p.mainloop()
