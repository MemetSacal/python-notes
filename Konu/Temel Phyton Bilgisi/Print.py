"""
print değeri aslında bildiğimiz bir şey fakat belirli parametreler var

sep parametresi = sep = "/" ==> gibi bir kullanım printin yanına gelenlere / koyar
* lı parametreler ise her karakteri ayırır
formatlama mantığı ise {} aşağıdaki gibi ama köşeli parantezler " içinde olacak
"""

print(1,3,5,7,9, sep = "\t")
print("-------------------------------------------")
print(1,3,5,7,9, sep = "\n")
print("-------------------------------------------")
print(1,3,5,7,9, sep = "/")
print("-------------------------------------------")
print(*"TBMM", sep =".")

a = 4
b = 3

print("{} ve {}'ün çarpımı {}'dir " .format(a, b, a*b))