#1
# def salom_ber(ism):
#     return f"Salom, <{ism}>!"
# print(salom_ber("sevinchoy"))

#2
# def kvadrat_top(son):
#     return son**2
# print(kvadrat_top(4))

#3
# def kattasini_top(a , b):
#     katta = max(a , b)
#     return katta
# print(kattasini_top(15 , 5))

#4
# def summa_hisobla(royhat):
#     summa = sum(royhat)
#     return summa
# royxat = [1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9 , 10]
# print(summa_hisobla(royxat))

#5
# def unli_hisobla(matn):
#     unli = 0
#     for i in matn:
#         if "a" in i or "A" in i or "o" in i or "O" in i or "e" in i or "E" in i or "u" in i or "U" in i or "i" in i or "I" in i:
#             unli += 1
#     return unli
# print(unli_hisobla("salom hammaga"))

#6
# x = 10
# def son_qoshish():
#     global x 
#     x += 1
#     return x
# print(son_qoshish())

#7
# kub = lambda a : a**3
# print(kub(10))

#8
# def kichigini_top(a , b , c):
#     katta = min(a , b , c)
#     return katta
# print(kichigini_top(15 , 2 , 3))

#9
# def sonlarni_yig(matn):
#     son = []
#     for raqam in matn:
#         if raqam.isdigit():
#             son.append(raqam)
#     return son
# print(sonlarni_yig("bu 2025 yil"))

#10
# def parol_kuchliligini_aniqla(parol):
#     if len(parol) >= 8:
#         return "kuchli"
#     else:
#         return "zaif"
# print(parol_kuchliligini_aniqla("salomlar"))
