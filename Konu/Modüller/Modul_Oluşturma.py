"""
Modüller de belirttiğim üzere python da tanımlı olan modülleri kullanabildiğimiz ya da github dan modülleri çektiğimiz
gibi kendimiz de modül oluşturabiliriz kendimiz bir modül oluşturmak istersek bunu aşağıda ki sırayla yaparız;

1. Herhangi bir tane klasör oluşturuyoruz
2. Modülümüz ve deneme python dosyamız aynı dizinde olması gerektiği için 2 tane python dosyasını aynı klasörün içinde
 oluşturuyoruz
3. modül1.py ve deneme.py dosyalarını oluşturuyoruz
4. modül1.py dosyasının içine istediğimiz kadar fonksiyonu yazıyoruz
5. son oralarak da deneme.py dosyasına bu modül1.py yi import edip kullanıyoruz

ben burada oluşturmak istediğim modül 1 dosyasını bu dosya olarak kabul edeceğim ve deneme dosyasını ise modüller
dosyası olarak kabul edeceğim yani burada oluşturduğum modülü modüller e import etmiş olup orada kullanacağım

burada oluşturulan modüller örnek ve basit modül örnekleri yani buraya nesneler yüklenebilir objeler taşınabilir gibi
şeyler var tabi ki detaylı bir modül yazıldığı zaman veya benzer bir şey yapıldığı zaman yani bir modülü tek bir dosyada
değil de birden fazla yerde kullanmak istersek eğer python35 dosyasının içinde ki lib kısmına yüklememiz gerekiyor yani
buradan da anlaşılacağı gibi modüllerin bulunduğu yer python35 klasörünün içinde bulunan lib dosyasıdır.
"""

programlama_dilleri = ["Python","Php", "C", "Java"]

def toplama (a,b,c):
    return a+b+c

def selamla (isim):
    return "Selam " + isim