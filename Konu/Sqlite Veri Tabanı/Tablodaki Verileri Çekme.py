"""
Tablo oluşturma ve Tablolara veri eklemeyi öğrendikten sonra bu tablolardan veri çekme kısmına gelelim bunun işin şu SQL
komutlarını kullanacağız hepsine detaylı değiniriz şimdilik genel bir göz atış

Select* From kitaplık : Tablodaki tüm bilgileri almamızı sağlar
Select İsim,Yazar From kitaplık : Tablodaki tüm bilgilerin sadece isim ve yazar özelliklerini almamızı sağlar
Select* From kitaplık where Yayınevi = 'Olympia' Sadece yayınevi özelliği olympia olanları alır
"""
import sqlite3

con = sqlite3.connect('kütüphane.db')

cursor = con.cursor()

def verileri_al():
    cursor.execute("Select * From kitaplık")
    liste = cursor.fetchall()
    print("Kitaplık Tablosunun Bilgileri")
    for i in liste:
        print(i)

def verileri_al2():
    cursor.execute("Select isim, Yazar From kitaplık")
    liste = cursor.fetchall()
    print("Kitaplık Tablosunun İsim ve Yazar Bilgileri")
    for i in liste:
        print(i)

def verileri_al3(yayınevi):
    cursor.execute("Select * From kitaplık where Yayınevi = ?",(yayınevi,))
    liste = cursor.fetchall()
    print("Kitaplık Tablosunda yayınevine göre Kitapları")
    for i in liste:
        print(i)

verileri_al()
print("****************************************************")
verileri_al2()
print("****************************************************")
verileri_al3("Olympia")
con.close()