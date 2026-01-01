"""
For döngüsünün mantığı aynı olsa bile yapısı
for eleman in veri_yapısı(liste,demet vs);
yapılacak işlemler
şeklinde ilerler

burada bir in operatörü kullandık bu operatör bir şeyin o veri yapısının içinde olup olmadığına bakıyor

listeler ve demetler içinde gezinmek aynı mantıkla ilerliyor fakat
sözlükler içinde gezinmek için sözlüklerde belirtmiş olduğumuz metodları kullanmamız gerekiyor
aşağıda ki örnekte items(tümü) keys(anahtarlar) ve values(değerler) metodları için bunu gösterdik
ama en altta ki örnekte gösterildiği üzere ben dict.keys deyip sadece anahtarları alsam bile doğru bir .format
kullanımı ile items kullanmış gibi bir sonuç alabiliyorum

While döngüsü yine aynı mantık ile ilerliyor sonsuz döngüye girmemek için index artırmayı unutmadığımız sürece sorun yok

bu iki döngüde de kullanabileceğimiz güzel bir fonksiyonumuz var

range fonksiyonu = bu yapı listelere oldukça benzer başlangıç bitiş ve opsiyonel olarak artırma değeri alıp liste gibi
bir sayı dizisi oluşturur.

range fonksiyonunun kullanımı için aşağıda örnekler bulunuyor görüldüğü üzere bu fonksiyonu * ile kullanmadığımız sürece
o döngüyü oluşturmak için bir döngü girmemiz gerekir o döngüyü oluşturmazsak da döngüyü bastırmaz bu yüzden biz burada
tekrar bir döngü oluşturmamak için * kullanıyoruz (* bu zaten her elemanı bastırmaya yarıyordu)

break ve continue ifadeleri  
"""
dict = {"bir" :1 , "iki" :2, "üç" :3, "dört" :4}
for i, j in dict.items():
    print("{} : {}".format(i, j))
print("******************************************")
for i in dict.keys():
    print("{} : {}".format(i, i))
print("******************************************")
for i in dict.values():
    print("{} : {}".format(i, i))
print("******************************************")
for i in dict.keys():
    print("{} : {}".format(i, dict[i]))
print("******************************************")

range(0,5)
for l in range(0,5):
    print("{} : {}".format(l,l))
print("******************************************")
print(*range(0,5))