"""
Pyhthon da kullanıcıdan girdi almak için (javada ki scanner mantığıyla düşünebilirsin) input kullanılıyor

input fonksiyonunu çalıştırdığımız zaman bizden bir girdi bekler o yüzden input fonksiyonunu kullanmadan önce
bir atama yapmamız gerekiyor ki kullanıcının girdiği veriyi kullanabilelim belli başlı kuralları vardır:

inputtan bize gelen değer her zaman stringtir bunu sayıya dönüştürmek için dönüşüm yapmamız gerekiyor

a,b,c = int(input("Lütfen 3 adet sayı giriniz: "))
print("1. sayı: ", a , "2.sayı: ", b, "3.sayı: ", c , "Girdiğiniz sayıların toplamı: ", (a+b+c))

bu şekilde bir kullanım yok int(input(...)) tek bir sayı döner, ama sen bunu 3 değişkene bölmeye çalışıyorsun bu yüzden
hata alırsın Eğer 3 ayrı girdi almak istiyorsan, split() kullanman lazım fakat yine de string döneceği için split de tek
başına yetmeyecektir o yüzden Sayıya çevirmek için map(int, ...) kullanman lazım yani doğru kullanım aşağıda ki gibi

a, b, c = map(int, input("Lütfen 3 adet sayı giriniz (boşlukla ayırın): ").split())
print("1. sayı:", a, "2. sayı:", b, "3. sayı:", c, "Toplam:", a+b+c)

ya da daha basit bir yol olarak 3 farklı input aldırırsın o ise

a = int(input("Lütfen birinci sayıyı giriniz:"))
b = int(input("Lütfen ikinci sayıyı giriniz:"))
c = int(input("Lütfen üçüncü sayıyı giriniz:"))
print("Girdiğiniz sayıların toplamı: " a + b + c)

şeklinde olur.
"""
a = input("Lütfen bir sayı giriniz:")
print("Kullanıcının girdiği sayı:" ,a ,"\t", type(a)) #görüldüğü gibi biz buraya hangi sayıyı girersek girelim string alıyor
print("-------------------------------------------")
#bu yüzden biz bu string değerini kullanabilmek için aşağıda ki gibi bir dönüşüm yapmak zorundayız
a = int(input("Lütfen bir sayı giriniz:"))
print("Kullanıcının girdiği sayı:",a ,"\t" , type(a))
print("-------------------------------------------")

