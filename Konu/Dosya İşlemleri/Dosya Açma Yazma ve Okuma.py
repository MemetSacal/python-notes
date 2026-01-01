"""
Bir dosyayı açmak için open() fonksiyonunu kullanırız yapısı ise open(dosya_adı,dosyada_yapılacak_işlem) şeklindedir
bu dosya adını istediğimiz şekilde belirleyebiliriz dosya erişme kipleri ise dosyada yapılacak işlemi belirler

w dosya kipi = write dan gelir dosya açmak ve yazmaya yarar eğer oluşturmak istediğimiz dizinde öyle bir dosya yoksa
w kipi bize o dizinde bir dosya oluşturur fakat eğer o dizinde o isimle bir dosya var ise dosyayı silip tekrar oluşturur

eğer aktifte bulunan bir dosyanın içinde w ile bir şey yazarsak o dosyada yazan her şeyi siler ve yeni bir dosya
oluşturur eğer biz aktifte bulunan bir dosyanın içine bir şey eklemek istersek;

a dosya kipi = append dan gelir ve dosyanın içine yeni bir şey ekler ve bunu dosyanın hemen sağ tarafına ekler

"""

file = open("bilgiler.txt","w",encoding="utf-8")
file.write("Mehmet Saçal")
file.close()
"""
Yukarıda ki örnekte dosyanın içinde türkçe bir karakter olan ç harfini yazmaya çalıştığım zaman bilgiler.txt dosyasının
içinde ç harfini okumuyor ve utf 8 ine tanımlanmadı diyor o yüzden de encoding ile encode ediyoruz 
"""

file = open("bilgiler.txt","a",encoding="utf-8")
file.write("\nOMÜ")
file.write(" Bilgisayar Mühendisliği")
file.write("\n4. Sınıf")
file.write("\nÖğrencisi")
file.close()

"""
Dosyanın içinde bulunan karakter sayısını bulmak için yani dosyayı okumak ve verileri almak için ise 
r dosya kipini kullanırız = read dan gelir dosyanın içinde yoksa dosya bulunmuyor tarzında hata verir
dosyalarda hem okuma hem yazma yapmak için r+ kipini kullanacağız 

"""
file = open("bilgiler.txt","r")
file.close()

"""
file = open("bilgiler2.txt","r",encoding="utf-8") tarzında bir şey yaptığımız zaman hata o dosyanın olmadığına dair bir
hata alırız bunu da try catch mekanizması ile takip edebiliriz
"""

try:
    file = open("bilgiler2.txt","r")
except FileNotFoundError:
    print("Dosya bulunamadı")
    print("*************************")

"""
Bir Dosyayı okumak için birden fazla yöntemimiz bulunuyor bunlardan ilk başta gelen 

For döngüsü = biz for döngüsüyle bir dosya okumak istediğimiz zaman bu i karakteri dosyanın her karakteri üzerinde gezip
her bir satırı ekrana basar
"""

file = open("bilgiler.txt","r",encoding="utf-8")

for i in file:
    print(i ,end="")
file.close()

print("\n*************************")
"""
read() fonksiyonu bu fonksiyonun içine bir değer vermezsek bütün dosyayı okur içine değer verince ise belirli kısmı okur
readline() fonksiyonu ise her çağırıldığında dosyanın sadece bir satırını okur 
"""

file = open("bilgiler.txt","r",encoding="utf-8")

içerik = file.read()
print("Dosyanın içeriği: ")
print(içerik)
file.close()
print("*************************")

"""
Dosyalarda kullanılan fonksiyonlar kısmına gelecek olursak 

Dosyaları kapatmayı unuttuğumuz dönemler olabilir bu gayet normal bir şeydir. python da dosyaları otomatik kapatacak bir
kod bloğu bulunuyor bu yüzden bundan sonra biz dosya işlemlerimizi şu blok içinde yapacağız 

with open (dosya_adı, dosya_kipi) as file:
Dosya işlemler

yani bunu örneklemek istersek 
"""
with open("bilgiler.txt","r",encoding="utf-8") as file:
    for i in file:
        print(i)  #bu kod bloğu dosyayı açar ve kodu okur sonra da işlem bitince kendiliğinden dosyayı kapatır
print("*************************")

"""
Dosyaları ileri geri saymak normalde dosyaları okurken dosyanın en başından başlamamız gerektiğini biliyoruz biz herhangi
bir yerden başlamak istersek seek() fonksiyonunu kullanacağız ama ondan önce dosyanın byteını söyleyen tell() fonksiyonuna
bakacağız 
"""

with open("bilgiler.txt","r",encoding="utf-8") as file:
    print(file.tell()) # şuanda dosyada herhangi bir şey yapmadığımız için 0 byte gösteriyo
    file.seek(20) # burada dosyanın 20. şeyine gidiyoruz bu yüzden
    print(file.tell()) # burada artık işlemi yapıyoruz ve dosyayı ona göre okuyor
print("*************************")

#biz bunları yaparken şu zamana kadar hala bir dosya okumadık sadece belirli byte a gidip kaç bytelık yer aldığını gördük
#şimdi ise atıyorum dosyanın 7. byteından sonrasını alıp 20 byte okumak istiyoruz onu yapmak için ise readı şöyle kullancaz

with open("bilgiler.txt","r",encoding="utf-8") as file:
    file.seek(7)
    icerik = file.read(20)
    print(icerik)
print("*************************")
"""
dosyalarda hem okuma hem yazma yapmak için r+ kipini kullanacağız 
"""
