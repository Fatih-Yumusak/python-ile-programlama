'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 29/11/2026
Açıklama: Vigenère arayüzü. Şifreleme fonksiyonu vigenere_model.py'den
import ediliyor. Enter tuşu da Şifrele butonu gibi çalışıyor.
'''

import tkinter as tk
from tkinter import messagebox
from vigenere_model import vigenere


class VigenerePenceresi:
    # pencereyi ve bileşenleri kurar
    def __init__(self):
        self.p = tk.Tk()
        self.p.title("Vigenère")

        self.metin = tk.StringVar()
        self.anahtar = tk.StringVar()
        self.sonuc = tk.StringVar()

        tk.Label(self.p, text="Metin").grid(row=0, column=0, sticky="w", padx=6)
        tk.Entry(self.p, textvariable=self.metin, width=24).grid(row=0, column=1, padx=6, pady=3)
        tk.Label(self.p, text="Anahtar").grid(row=1, column=0, sticky="w", padx=6)
        tk.Entry(self.p, textvariable=self.anahtar, width=24).grid(row=1, column=1, padx=6, pady=3)

        butonlar = tk.Frame(self.p)
        butonlar.grid(row=2, column=0, columnspan=2, pady=4)
        tk.Button(butonlar, text="Şifrele", width=8, command=self.sifrele).pack(side="left", padx=4)
        tk.Button(butonlar, text="Çöz", width=8, command=self.coz).pack(side="left", padx=4)

        tk.Label(self.p, textvariable=self.sonuc, fg="navy",
                 font=("Arial", 13)).grid(row=3, column=0, columnspan=2, pady=6)

        self.p.bind("<Return>", self.sifrele)

    # anahtar boş mu ya da harf dışı karakter var mı kontrol eder
    def anahtar_dogru_mu(self):
        if not self.anahtar.get().isalpha():
            messagebox.showerror("Hata", "Anahtar boş olamaz ve sadece harf içermeli.")
            return False
        return True

    # şifreleme (buton ve Enter aynı metodu çağırıyor, o yüzden olay=None)
    def sifrele(self, olay=None):
        if self.anahtar_dogru_mu():
            self.sonuc.set(vigenere(self.metin.get(), self.anahtar.get(), 1))

    # çözme
    def coz(self):
        if self.anahtar_dogru_mu():
            self.sonuc.set(vigenere(self.metin.get(), self.anahtar.get(), -1))


if __name__ == "__main__":
    VigenerePenceresi().p.mainloop()
