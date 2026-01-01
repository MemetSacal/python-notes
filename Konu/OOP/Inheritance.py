"""
inheritance mantığı tamamıyla aynı yani ortak özellikleri ve metodları tekrar tekrar sınıfların içinde tanımlamak yerine
bir tane ana class tanımlayıp bu classların bu classın özelliklerini ve metodlarını almalarını sağlayabiliriz.
inherit ettiğimiz yani miras aldığımız bir class a yeni metodlar da ekleyebiliriz
"""

class Çalışan():
    def __init__(self, isim, maaş, departman):
        print("Çalışan sınıfının init fonksiyonu")
        self.isim = isim
        self.maaş = maaş
        self.departman = departman

    def bilgilerigoster(self):
        print("Çalışan sınıfının bilgileri.....")

        print("İsim : {} \nMaaş: {} \nDepartman: {}\n".format(self.isim, self.maaş, self.departman))

    def departman_degistir(self, yeni_departman):
        print("Departman değişiyor....")
        self.departman = yeni_departman

class Yönetici(Çalışan):
    pass

yönetici1 = Yönetici("Mehmet Saçal",3000,"API team")

class Yönetici(Çalışan):
    def zam_yap(self,zam_miktarı):
        print("Maaşa zam yapılıyor....")
        self.maaş += zam_miktarı

"""
method override mantığı yani bir metodu iptal etme veya farklı şekilde kullanma mantığı tabi ki burada da var bunun
örneklerine girmeyeceğim çünkü direkt olarak aynı isimde benzer veya farklı işlemleri yapan 2 metod tanımlamaktan 
bahsediyoruz zaten aşağıda tanımlayacağımız anahtar kelime de bunun örnekleri olacak
super anahtar kelimesi özellikle override ettiğimiz bir metodun içinde aynı zamanda miras aldığımız bir metodu kullanmak
istersek kullanılabilir Yani super en genel anlamıyla miras aldığımız sınıfın metodlarını alt sınıflardan kullanmamızı sağlar
yukarıda ki örneği açarak ilerleyecek olursak 
"""


class Yönetici(Çalışan):

    def __init__(self, isim, maaş, departman, kişi_sayısı):  # Sorumlu olduğu kişi sayısı
        super().__init__(isim, maaş,
                         departman)  # 3 tane özelliği Çalışan fonksiyonunun init fonksiyonuyla hallediyoruz.

        print("Yönetici sınıfının init fonksiyonu")

        self.kişi_sayısı = kişi_sayısı  # Ekstra özelliği de kendimiz yazıyoruz.

    def bilgilerigoster(self):
        print("Yönetici sınıfının bilgileri.....")

        print(
            "İsim : {} \nMaaş: {} \nDepartman: {}\nSorumlu kişi sayısı: {}".format(self.isim, self.maaş, self.departman,
                                                                                   self.kişi_sayısı))

    def zam_yap(self, zam_miktarı):
        print("Maaşa zam yapılıyor....")
        self.maaş += zam_miktarı

c = Yönetici("Dilara Saçal",5000,"API team",15)
"""
Burada super().__init() diyerek Çalışan sınıfının metodunu özel olarak çağırarak isim, maaş , departman özelliklerini bu
metodla belirledik.
"""