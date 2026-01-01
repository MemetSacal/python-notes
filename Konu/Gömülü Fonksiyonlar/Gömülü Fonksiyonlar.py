"""
Map fonksiyonu = map(fonksiyon,üzerinde gezinilecek demet liste vb) gönderilen fonksiyonu her bir elemanda uygular ve bir
map objesi olarak bize geri döne burada tanımlı olan fonksiyonu önceden de belirleryebiliriz aynı zamanda mapin içinde
de belirleyebiliriz örneklere gelelim
"""
def double (x):
    return x*2
print(list(map(double,[1,2,3,4,5]))) #yukarda tanımladığımız double fonksiyonunu kullandık

print(list(map(lambda x:x**2,[1,2,3,4,5]))) #içerde lambda ile tanımladığımız kare almayı kullandık

liste1 = [1,2,3,4,5]
liste2 = [6,7,8,9,10]

print(list(map(lambda x,y:x*y , liste1,liste2)))
print("*************************")

#burada ise lambda ile fonksiyon tanımladık ve bu fonksiyondaki değişkenleri yukardaki listelerden aldık

"""
Reduce fonksiyonu = reduce(fonksiyon,üzerinde gezinilecek demet liste vb) bu fonksiyon ise aldığı fonksiyonu 
listenin ilk 2 elemanına uygular ve çıkan sonucu 3.elemanına uygular ve bu şekilde devam ederek liste bitince yeni bir
değer olarak döner
örneklere gelmeden önce reduce fonksiyonu son sürümlerde functools modülüne taşındı yani reduce ü kullanmak için 
functoolsu import etmen gerekir 
karışık bir fonksiyon gibi gözükebilir aşağıda ki örneklerde netleşecek 
"""

from functools import reduce
def toplama(x,y):
    return x+y
print(reduce(toplama,[12,18,15,25,10]))
"""
reduce bunu yaparken 12+18 = 30+15 = 45+25 = 70 + 10 = 80 olarak ilerleyip cevabı o şekilde veriyor bu işlem toplama
çarpma bölme gibi şeylerde çok elzem bir şey değil baktığımız zaman çünkü yani değerleri zaten o şekilde topluyoruz vs
olarak ilerliyoruz peki bu reduce fonksiyonu neden önemli sadece sayılar üzerinden gidersek bunu çok anlamayabiliriz
ama string mantığı ile ilerlersek yani değerini anlarız 

Yani reduce, listeyi tek bir değere indirgeme işinde işe yarıyor.
Toplama/çarpma dışında en çok şu tarz yerlerde kullanılır:
Birden fazla stringi özel kurallarla birleştirmek
Çok karmaşık objeleri tek objeye indirgemek (mesela dictionary merge işlemi)
Data pipeline mantığında kademeli işlemler

gelelim örneğe aşağıda ki örnekle öncelikle merhabayla benimi birleştirir sonra merhaba benim adım yapar ve o şekilde
ilerleyerek sonuca ulaştırır 
"""
from functools import reduce
kelimeler = ["Merhaba ", "benim ", "adım ", "Mehmet ", "Saçal"]
def camel_case(biriken, yeni):
    return biriken + yeni.capitalize()
sonuc = reduce(camel_case, kelimeler)
print(sonuc)
print("*************************")

"""
Filter fonksiyonu = filter(fonksiyon,üzerinde gezinilecek demet liste vb) filter() fonksiyonu birinci parametre olarak 
mutlaka mantıksal değer dönen (True , False) bir fonksiyon alır ve liste gibi veritiplerinin her bir elemanına bu
fonksiyonunu uygular. filter sadece True sonuç çıkaran değerleri alarak bir tane filter objesi döner.
"""
def asal_mi(x):
    i = 2
    if (x == 1):
        return False # Asal değil
    elif(x == 2):
        return True # Asal sayı
    else:
        while(i < x):
            if (x % i == 0):
                return False # Asal Değil
            i += 1
    return True
print(list(filter(asal_mi,range(1,1000)))) #range ile verilen aralıkta ki asal sayıları döndürür
print("*************************")

"""
zip fonksiyonu = bunu direkt örnekten anlayalım çünkü bu fonksiyon iki listeyi birbiriyle gruplamaya yarıyor
bu fonksiyon aynı anda 2 liste üzerinde gezinmek için çok kullanılan güzel bir fonksiyondur
"""
liste1 = [1, 2, 3, 4, 5]
liste2 = [6, 7, 8, 9, 10, 11]

# sonucu [(1,6),(2,7),(3,8),(4,9),(5,10)] yapmaya çalışalım. bunu yapmak için ya aşağıdaki gibi bir while döngüsü yazıcaz

i = 0
sonuc = list()
while i < len(liste1) and i < len(liste2):
    sonuc.append((liste1[i], liste2[i]))
    i += 1
print(sonuc)
print("*************************")
print(list(zip(liste1,liste2))) # ya da bu şekilde bir zip fonksiyonu kullanıcaz
print("*************************")

"""
Enumerate fonksiyonu = listede olan her bir elemanı indexleriyle beraber oluşturmaya yarar evet bunu for döngüsünde de 
yapabiliyorduk aşağıda hem for döngüsü hem de enumerate fonksiyonu ile yapalım
"""
liste = ["Elma", "Armut", "Muz", "Kiraz"]

# sonucu [(0,'Elma'),(1,'Armut'),(2,'Muz'),(3,'Kiraz')] yapmak istiyoruz.

sonuç = list()

i = 0

for a in liste:
    sonuç.append((i, a))
    i += 1
print(sonuç)
print("*************************")
liste = ["Elma","Armut","Muz","Kiraz"]
print(list(enumerate(liste)))