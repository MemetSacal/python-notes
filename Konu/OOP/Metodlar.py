"""
Sınıfların arasında metodları yani fonksiyonları nasıl ekleyeceğimiz konusuna gelelim
"""
class Yazılımcı():
    def __init__(self,isim, soyisim, numara, maaş, diller):
        self.isim = isim
        self.soyisim = soyisim
        self.numara = numara
        self.maaş = maaş
        self.diller = diller

    def bilgilerigöster(self):
        print("""
    Yazılımcı objesinin özellikleri:
    
        İsim: {}
        Soyisim: {}
        Numara: {}
        Maaş:{}
        Bildiği Diller: {}""".format(self.isim, self.soyisim, self.numara, self.maaş, self.diller))

yazılımcı = Yazılımcı("Mehmet", "Saçal", 12345,3000,["Java,Python,C,Ruby"])
yazılımcı.bilgilerigöster()
