'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 29/11/2026
Açıklama: VKİ hesaplayıcı. Kilo Entry'den (DoubleVar), boy Scale'den (IntVar)
alınır. Hesap vki_model.py içindeki VKI sınıfında yapılıyor, yazının rengi
duruma göre değişiyor.
'''

import tkinter as tk
from tkinter import messagebox
from vki_model import VKI


class VkiPenceresi:
    # pencereyi ve bileşenleri kurar
    def __init__(self):
        self.p = tk.Tk()
        self.p.title("VKİ")

        self.kilo = tk.DoubleVar(value=70)
        self.boy = tk.IntVar(value=175)

        tk.Label(self.p, text="Kilo (kg)").grid(row=0, column=0, sticky="w", padx=6)
        tk.Entry(self.p, textvariable=self.kilo, width=8,
                 justify="right").grid(row=0, column=1, padx=6, pady=4)
        tk.Label(self.p, text="Boy (cm)").grid(row=1, column=0, sticky="w", padx=6)
        tk.Scale(self.p, from_=140, to=210, orient="horizontal",
                 variable=self.boy).grid(row=1, column=1, padx=6)
        tk.Button(self.p, text="Hesapla", command=self.hesapla).grid(
            row=2, column=1, sticky="e", padx=6, pady=4)
        self.sonuc = tk.Label(self.p, text="")
        self.sonuc.grid(row=3, column=0, columnspan=2, pady=6)

    # modeli çağırıp sonucu renkli yazar
    def hesapla(self):
        try:
            kilo = self.kilo.get()
        except tk.TclError:
            messagebox.showerror("Hata", "Kilo için sayı girin.")
            return
        if kilo <= 0:
            messagebox.showerror("Hata", "Kilo pozitif olmalı.")
            return

        v = VKI(kilo, self.boy.get())
        durum = v.durum()
        # duruma göre renk
        if durum == "Zayıf":
            renk = "blue"
        elif durum == "Normal":
            renk = "green"
        elif durum == "Fazla kilolu":
            renk = "orange"
        else:
            renk = "red"
        self.sonuc.config(text=f"VKİ: {v.deger():.2f} · {durum}", fg=renk)


if __name__ == "__main__":
    VkiPenceresi().p.mainloop()
