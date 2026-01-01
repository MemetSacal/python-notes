"""
String mantığında ise temel kısımda 3 oluşturma yöntemi var
1. "string"
2. 'string'
3. bu kısımda 3 er tane çift tırnağın arasında oluyor buraya yazınca comment bozuluyor ondan yazamadım

stringler nasıl başlarsa öyle bitmek zorunda

Stringler python da birer dizidir ve indeks mantığıyla ilerler ilk harf 0 son -1 aşağıda örnek var

uzun bir stringin belirli bir kısmını almak istersek [başlama indeksi :bitiş indeksi : atlama değeri

stringin uzunluğu nasıl bulunur sorusuna gelecek olursak python de len() fonksiyonu var

python da stringler değiştirilemez

python da stringler sayılar gibi toplanıp çarpılabilir
"""
m = """Mehmet"""
print(m)
print("--------------------------------------------")
# mesela burada h harfine erişmek için kelimenin 3. harfi ama indeks muhabbetinden 2 olarak alıcaz yani
print(m[2])
print(m[-1])
print(m[0])
print("-------------------------------------------")
z = "Java' dan sonra Python öğreniyorum bakalım ne olacak"
print(z)
print("-------------------------------------------")
# sadece Python öğreniyorum kısmı çıksın istedik
print(z[15:34:1])
print("-------------------------------------------")
# sonradan gelen kısmı alsın
print(z[15:])
print("-------------------------------------------")
print(len(z))
print("-------------------------------------------")
a = "Mehmet"
b = "Saçal"
print(a + " " +  b)
