"""""
öncelikle python da kodu .py uzantılı dosyaya yazarız fakat .venv uzantılı dosya kodu çalıştırır
Değişkenler aynı mantıkla ilerliyor fakat python dinamik bir yapı aşağıda örnekler var
e yi sonradan değiştirmeme gerek de yok baktığımız zaman zaten gözüküyor aynı şey stringler için de geçerli
Ama tabi ki  belirli kurallar var 
javada olan i+=1 gösterimi gibi şeyler pythonda da var yani i = i + i ==> i+= 1 


bu kurallar ise 
1 = değişken isimleri sayı ile başlayamaz
2 = değişken ismi kelimelerden oluşuyorsa boşluk olamaz
3 = değişken içinde sadece _ sembolü kullanılabilir
4 = python da tanımlı anahtar kelimeler değişken ismi olarak kullanılmaz

python da yine çok güzel bir özellik var  elimizde 2 değer olsun bu 2 değeri değiştirmek için 
k,l = l,k tarzında bir kullanım var aşağıda örneği var zaten 

python da temel + - * / işlemleri haricinde bulunan bazı operatörler daha var bunlar 

tamsayı bölmesi = // bu işlem 15/2 dediğimiz zaman 7 sonucunu verir
kalan = % bu işlem ise 15/2 dediğimiz zaman 1 sonucunu verir
üssünü bulma = ** bu işlem ile ise 2**3 = 2*2*2 = 8 4** (1/2) = 2 gibi sonuçlar verir

"""""
a = 2 + 4
b = 8 - 9
c = 9/11
d = 33 / 4
print("-------------------------------------------")

print(a)
print(b)
print(c)
print("-------------------------------------------")

e = d / c + b - a
print(e)
print("-------------------------------------------")

print(type(e))
e = 13
print("-------------------------------------------")

print(type(e))
print("-------------------------------------------")

e = "mehmet"
print(type(e))
print("-------------------------------------------")

k = 5
print(k)
print("-------------------------------------------")
l = 8
print(l)
print("-------------------------------------------")
k,l = l,k
print(k)
print(l)
print("-------------------------------------------")