"""
Python da her bir dosya aslında bir modüldür ve her bir modül içinde fonksiyonlar sınıflar ve objeler barındırır
biz de bu modülleri projeye dahil edip o fonksiyonlardan yararlanabiliriz.

Bazı modüller python da otomatik kayıtlıdır onlara erişebildiğimiz gibi github üzerinden de modül çekebiliriz bunun
yanı sıra kendimiz de bir modül oluşturabiliriz fakat kapsamlı ve güzel bir modül oluşturmak biraz kapsamlı bir iştir

Örnek modül kullanımı olarak python da otomatik tanımlı olan math modülünün örneklerine bakalım bunun için öncelikle
modülü içeri aktarmamız gerekir bunun için de değişik 2 yol vardır ve ikisinin de birbirine kıyasla belirli üstünlükleri
bulunuyor bunlardan birincisi

import modül_adı şeklinde import edebiliriz bir modülün içinde bulunan fonksiyonları görmek için;
dir(modül_adı) o modülün içinde ki fonksiyonların ne işe yaradığını anlamak için;
help(modül_adı) şeklinde kullanımlar mevcuttur

bir modül içinde ki bir fonksiyonu kullanmak için ise gayet mantıklı olarak
modül_adı.fonksiyon_adı örnekler aşağıda

burada şöyle bir nokta var ben tanımlı olan bir a modülünü b olarak kullanmak istersem yani örneğin burada geçerli olan
math modülünü matematik olarak kullanmak istersem as diye bir anahtar sözcük kullanmam lazım yani

import modül_adı as "Kullanmak istediğim kelime" bunun örneği olarak aşağıda math fonksiyonunu matematik olarak kullandık

şimdi gelelim modülü içeri aktarmamız için 2. yol olan

from modül_adı import* kullanımına burada ki * her fonksiyonu dahil ettiğimizi söylüyor bize bunun güzelliği ise bir
modülde ki bir fonksiyonu kullanmak için modül_adı.fonksiyon_adı yapmana gerek yok direkt olarak fonksiyon_adı girmen
yeterli oluyor tabi biz bir modülün içinde sadece belirli bir fonksiyonu kullanacaksak;
from modül_adı import fonksiyon_adı şeklinde bir kullanım yapabiliriz
"""
import math

print(dir(math))
print("************************************************")
print(help(math))
print("************************************************")

print(math.factorial(6))
print("************************************************")

import math as matematik
print(matematik.factorial(5))
print("************************************************")

from math import*
print(factorial(7))
print("************************************************")

# KENDİ OLUŞTURDUĞUMUZ MODÜLÜ KULLANMA KISMI

import Modul_Oluşturma
print(Modul_Oluşturma.selamla("Memet"))
print("***************************************************")
print(Modul_Oluşturma.programlama_dilleri)
print("***************************************************")
print(Modul_Oluşturma.toplama(3,4,5))