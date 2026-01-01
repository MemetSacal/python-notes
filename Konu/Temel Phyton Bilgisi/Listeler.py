"""
Listeler de Stringler gibi indekslenebiliyorlar fakat bunlar parçalanabiliyor ve değişik işlemler yapılır
ve tabi ki listelerin stringlerden önemli farkları da bulunmaktadır
len fonksiyonu ile listede kaç eleman olduğunu bulabiliriz
append metodu = verdiğimiz değeri listeye ekler
pop metodu = listeden eleman atar içine bir şey girmezsen en sondakini atar
sort metodu = sayıları sıralar
-------------------------------------------------------------------------------------------------------
Demetler (Tuplelar) = Listelere oldukça benzerdir ancak bunlar değiştirilemez ve yine farklı elamanlar girer
Demetlerin 2 tane fonksiyonu vardır çünkü biz demetleri değiştiremiyoruz.
count metodu = bir değerin kaç defa geçtiğini söyler
index metodu = bir elemanın kaçıncı index olduğunu söyler 
"""
liste = ["Elma", 35, "Merhaba" , 3.14, 5]
print(liste)
print("-------------------------------------------")

print(type(liste))
# Görüldüğü üzere listere farklı elemanlar girebilir ve aynı zamanda boş da olabilir
print("-------------------------------------------")
print(len(list(liste)))
print("-------------------------------------------")
liste.append(1)
print(liste)
print("-------------------------------------------")
liste.pop(2)
liste.pop(0)
print(liste)
print("-------------------------------------------")
liste.sort()
print(liste)
print("-------------------------------------------")
demet = (1,2,3,4,5,6,1,2,3,4,5,6,1,2,3,4,5,6,1,2,3,4,5,6)
print(demet)
print(type(demet))
print("-------------------------------------------")
print(demet[::-1]) #tersten başla demek
print("-------------------------------------------")
print(demet.count("Merhaba"))
