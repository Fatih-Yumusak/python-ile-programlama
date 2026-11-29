'''
Ad Soyad: Fatih Yumuşak
Öğrenci No: 20253006032
Tarih: 29/11/2026
Açıklama: Hafta 8'deki Kesir sınıfı, bonus hesap makinesi için ayrı modülde.
'''


def ebob(a, b):
    '''Öklid algoritmasıyla en büyük ortak böleni bulur.'''
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


class Kesir:
    '''Pay ve paydadan oluşan, her zaman sade tutulan kesir.'''

    # kesri sadeleştirir, paydayı pozitif yapar
    def __init__(self, pay, payda=1):
        if payda == 0:
            raise ZeroDivisionError("Payda sıfır olamaz")
        if payda < 0:
            pay, payda = -pay, -payda
        b = ebob(pay, payda)
        if b == 0:
            b = 1
        self.pay = pay // b
        self.payda = payda // b

    # kesri metin olarak verir, payda 1 ise sadece pay
    def __str__(self):
        if self.payda == 1:
            return str(self.pay)
        return str(self.pay) + "/" + str(self.payda)

    # toplama
    def __add__(self, diger):
        return Kesir(self.pay * diger.payda + diger.pay * self.payda,
                     self.payda * diger.payda)

    # çıkarma
    def __sub__(self, diger):
        return Kesir(self.pay * diger.payda - diger.pay * self.payda,
                     self.payda * diger.payda)

    # çarpma
    def __mul__(self, diger):
        return Kesir(self.pay * diger.pay, self.payda * diger.payda)

    # bölme
    def __truediv__(self, diger):
        return Kesir(self.pay * diger.payda, self.payda * diger.pay)
