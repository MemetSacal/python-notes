"""
OOP mantığı yine javada ki gibi aynı yani her şey bir nesnedir ama tabi ki yazılımda ufak tefek farklar var
classlardan nesneler oluştururuz
"""
class Araba():
    model = "Passat"
    renk = "Beyaz"

araba1 = Araba()
print(araba1.model)
print(araba1.renk)
print("**************")
araba2 = Araba()
print(araba2.model)
print(araba2.renk)

"""
Biz burada her objeyi class da tanımlı değerlerle oluşturduk fakat her bir objeyi başlangıçta farklı değerlerle
oluşturmamız için her bir objeyi oluştururken objelerin değerlerini göndermemiz gerekiyor bunun için de özel bir method
olan __init__ metodunu kullanmamız gerekiyor bu init metodu bit constructordur objeyi oluştururken otomatik olarak 
çağırılan ilk fonksiyondur
burada ki self anahtar kelimesi objeyi gösteren bir referanstır en başta bulunması gereken bir parametredir
yani bir objenin bütün özelliklerini ve referanslarını self ile kullanabiliriz aşağıda ki örneğe bakarsak
self parametresini javada ki this e benzetebiliriz 
"""

class Car():
    def __init__(self, model, renk):
        self.model = model
        self.renk = renk

car1 = Car("Passat","Beyaz")
car2 = Car("Mercedes","Kırmızı")
print("**************")
print(car1.model)
print(car1.renk)
print("**************")
print(car2.model)
print(car2.renk)

"""
Yukarıda ki örneklere bakıldığı zaman ilk başta init metodunu kullanmadığımız zaman bir değer ataması yapamadık yani
oluşturulan araba1 ve araba2 nesneleri aynı değerleri bastırdı ama biz init i kendimiz tanımladığımız zaman car1 ve car2
nesnelerini farklı bir şekilde tanımlayabildik
"""

"""
Java ile bir benzerlik yakalamak istersek eğer javada atıyorum 
public class Araba {
    private String model;
    private String renk;

    public Araba(String model, String renk) {
        this.model = model;
        this.renk = renk;
    }
}
olarak kullanılacak olan class nesne yapısını biz python da 

class Car():
    def __init__(self, model, renk):
        self.model = model
        self.renk = renk

şeklinde yapabildik yani evet bir bakıma javada () içinde tanımladığımız parametreler i biz python da init metodu ile 
tanımlayabildik pythonun yine güzelliklerinden birisi pythonda objeyi oluşturduktan sonra atıyorum 
araba.hız = 200 gibi yeni bir özellik ekleyebilirsin ama sen bunu javada yapmaya çalışırsan derleme hatası alırsın  
"""