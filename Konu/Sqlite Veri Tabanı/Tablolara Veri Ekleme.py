"""
Az önce ki tablo oluşturma adlı class da zaten tablomuzu oluşturduğumuz için tekrar tekrar tablo oluşturmamıza gerek yok
con ile o tabloya bağlanıp istediğimiz fonksiyonu tanımladığımız ve çalıştırdığımız zaman yine verilerimizi ekleriz
fakat yine de CREATE TABLE IF NOT EXISTS kullanmaktan zarar gelmez çünkü bu komut belirttiğimiz gibi o tablo varsa
bir şey yapmıyor eğer yoksa tabloyu oluşturuyor ben aşağıda kullanmadım çünkü sade versiyonunu da göstermek istedim
"""
import sqlite3

con = sqlite3.connect("kütüphane.db")

cursor = con.cursor()
"""
Oluşturduğumuz kitaplık tablosuna veri eklemek için INSERT INTO 'tablo adı' VALUES(eklemek istediğimiz veriler)
komutunu kullanıyoruz
"""
def veri_ekle(): #bu metod sabit veri
    cursor.execute("INSERT INTO kitaplık VALUES ('Dönüşüm','Franz Kafka','Olympia',80)")
    con.commit()
"""
Yukarıda kullandığımız yöntem harici olarak insert intonun içine ? leri koyarak demetler içinde de belirtebiliriz 
bunu yaptığımız haliyle kullanıcının veri girmesi beklenir ve o veriler demetler tarafından eşlenerek sql de gerekli 
tabloların yerine geçerler örnek aşağıda bunun kullanımı daha değerli 
"""

def veri_ekle2(isim,yazar,yayınevi,sayfa_sayısı): #bu metod dinamik veri
    cursor.execute("INSERT INTO kitaplık values (?,?,?,?)",(isim,yazar,yayınevi,sayfa_sayısı))
    con.commit()

isim = input("İsim:")
yazar = input("Yazar:")
yayınevi = input("Yayınevi:")
sayfa_sayısı = int(input("Sayfa Sayısı:"))
veri_ekle2(isim,yazar,yayınevi,sayfa_sayısı)

con.close()