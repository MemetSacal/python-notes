"""
Kümeler yani sets matematikte de olduğu gibi bir elemandan sadece bir tane tutan veri tipleridir

Kümelerde de listeler gibi for döngüsü üzerinde gezinilebilir

Bir kümenin elemanlarına direkt olarak ulaşılamaz yani ya bir for döngüsüyle oluşturursun ya da listeye çevirirsin.

                                Kümelerin methodları

add methodu = kümeye eleman eklemeye yarar
difference methodu = iki kümenin birbirinden farkını bulmak için kullanılır
difference.update methodu = birinci kümenin ikinci kümeden farkını dönerek birinci kümeyi bu farka göre günceller
discard methodu = verilen değeri kümeden çıkarmak için kullanılır
intersection methodu = iki kümenin kesişimini bulur
intersection_update methodu = iki kümenin kesişimini bulur ve birinci kümeyi bu kesişime göre günceller
isdisjoint methodu = Bu metod, eğer iki kümenin kesişim kümesi boş ise True, değilse False döner.
issubset methodu = Bu metod , birinci küme ikinci kümenin alt kümesiyse True, değilse False döner.
union methodu = Bu metod, iki kümenin birleşim kümesini döner.
update methodu = Bu birinci kümeyle ikinci kümenin birleşim kümesini döner ve birinci kümeyi buna göre günceller.
"""

x = {1,2,3,4,5,6,7,8,9,10}
y = {5,6,7,8,9,10,11,12,13}

print("************************************") # burada difference kullandık ve sonuç 1 2 3 4 çıktı x y hala aynı
print(x.difference(y))
print(x)
print(y)
print("************************************")# burada difference_update kullandık ve artık x değişti
print(x.difference_update(y))
print(x)
print("************************************")
x = {1,2,3,4,5,6,7,8,9,10}
y = {5,6,7,8,9,10,11,12,13}
print(x.intersection(y))
print(x.union(y))

