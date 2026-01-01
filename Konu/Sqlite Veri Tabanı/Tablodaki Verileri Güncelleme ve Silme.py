"""
Tablolarda Veri Güncelleme işlemi için şu şekilde bir sorgu kullanılır:
Update kitaplık set Yayınevi = 'Everest' where Yayınevi = 'Doğan Kitap' biz bu sorguyu yaptığımız zaman
Yayınevi 'Doğan Kitap' olan kitapların Yayınevi bilgilerini 'Everest' e günceller.
"""
import sqlite3

con = sqlite3.connect('kütüphane.db')

cursor = con.cursor()

def verigüncelle(yayınevi):
    cursor.execute("Update kitaplık set Yayınevi = ? where Yayınevi =  ?",("Everest",yayınevi))
    con.commit() # sadece veri tabanını güncellemek için kullanılır

"""
Tablolarda ki verileri silmek için şu şekilde bir sorgu kullanılır:
Delete From kitaplık where Yazar = 'Franz Kafka' -- Yazar özelliği 'Franz Kafka' olan kitapları tablodan siler.
"""
def verilerisil(yazar):
    cursor.execute("Delete  From kitaplık where Yazar = ?",(yazar,))
    con.commit()
verilerisil("Franz Kafka")