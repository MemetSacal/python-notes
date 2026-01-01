"""
Sözlükler yani dictionaryler anahtar değer ilişkisine sahip olurlar
sözlüklerde anahtar kelimelerle eriştiğimiz için indeksin sıranın bir önemi yoktur
sözlüklerin kendi içinde çok methodu var fakat şu anlık şu 3 ü kullanılacak

:keys methodu = sadece anahtarları alır
:values methodu = sadece değerleri alır
:items methodu = tüm sözlüğü alır demetler halinde önüne getirir 
"""
b = {"bir":1, "iki":2, "üç" : 3, "dört" :4}
print(type(b))
print(b["üç"])

a = {"bir": [1,2,3], "iki": [[4,5],[6,7],[8,9]], "üç" : 24}
print(a["iki"])
print(a.keys(),a.values(),sep= "\n" )
print(a.items(),sep= "\n" )