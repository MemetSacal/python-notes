"""
veri tabanının ne olduğunu zaten biliyoruz fakat burada sql ile ilgili önemli bilgi sunucusuz bir db olduğu

Sql dilini incelemek isterseniz şu siteye bakabilirsiniz : https://www.w3schools.com/SQL/deFault.asp

Sqlite Veritabanı Oluşturma
            1. import sqlite3 -  Modülümüzü dahil ediyoruz.
            2. con = sqlite3.connect("kütüphane.db") - kütüphane.db veritabanını oluşturup bağlanıyoruz.
            Eğer öyle bir veritabanı varsa bağlanıyoruz. Bağlantıyı con isimli bir değişkene atıyoruz.
            3.  database üzerinde Sql sorgularını çalıştırmak için cursor bir tane imleç oluşturuyoruz.
            "cursor =  con.cursor()
            4. Veritabanı işlemlerinin sonunda con.close() ile bağlantımızı koparıyoruz.
            Veritabanına bağlantı işlemini şu şekilde bir kod ile yapabiliriz.
"""

"""
Kitaplık Tablosu oluşturma
Veritabanında kitaplık isimli bir tablo oluşturmak için şu 2 sorgudan birini kullanabiliriz.

CREATE TABLE kitaplık (İsim TEXT, Yazar TEXT, Yayınevi TEXT , Sayfa_Sayısı INT) 

Bu sorgu kitaplık isimli bir tablo oluşturacak ve bu tablonun özellikleri 
İsim (TEXT --> String),Yazar(TEXT --> String),
Yayınevi (TEXT ---> String),
Sayfa_Sayısı(INT --- int) olacak.

Ancak bu sorguyu arda arda çalıştırırsak "Tablo Already Exists" hatası alacağız.

CREATE TABLE IF NOT EXISTS kitaplık (İsim TEXT, Yazar TEXT, Yayınevi TEXT , Sayfa_Sayısı INT)
Bu sorgu tablo yoksa oluşturacak, tablo varsa hata vermeyecektir.
"""

import sqlite3 # Sqlite'yı dahil ediyoruz

con = sqlite3.connect("kütüphane.db") # Tabloya bağlanıyoruz.

cursor = con.cursor() # cursor isimli değişken veritabanı üzerinde işlem yapmak için kullanacağımız imleç olacak.

def tablo_olustur():
    cursor.execute("CREATE TABLE IF NOT EXISTS kitaplık (isim TEXT, Yazar TEXT,Yayınevi TEXT,Sayfa_Sayısı INT) ")
    con.commit() # Sorgunun veritabanı üzerinde geçerli olması için commit işlemi gerekli.
tablo_olustur()
con.close() # Bağlantıyı koparıyoruz.
