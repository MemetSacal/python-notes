"""
fonksiyonların mantığı aynı ilerliyor yani çok önemli fakat fonksiyon oluşturmak biraz farklı
python da bi fonksiyon oluşturmak için def anahtar sözcüğü kullanırız yani yapısı

def fonksiyon_adı (parametreler(opsiyonel))
    fonksiyon bloğu
    yapılacak işlemler
    dönüş değeri - opsiyonel

    şeklinde ilerleyecek,

fonksiyonlarda return mantığı da aynı yere çıkıyor yani return olmazsa değeri kullanamazsın ve return den sonra fonk biter
return olmayan fonksiyonlar void fonksiyon olarak geçer

Lambda ifadeleri

etiket = lambda parametre1, parametre2,.....: işlem aşağıda lambda örneği var fakat büyük projelerde kullanılmaz genelde
tek işlem yapanlarda kullanılır
"""
def ayir():
    print("******************************************")

def ikiylecarp(x): # bu basit bir fonksiyon
    return x * 2
print(ikiylecarp(3))

ayir()

uclecarp = lambda x : x * 3 # bu ise basit bir lambda fonksiyonu
print(uclecarp(3))
