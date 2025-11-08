# def salom_ber():
#     print("salom")


# salom_ber()

# def kvadrat_top(a):
#     b = a**2
#     return b
# print(kvadrat_top(6))

# def kub_top(a):
#     b = a**3
#     return b
# print(kub_top(3))

# kopaytma = 1
# def faktorial_top(n):
#     for i in range(1 , n+1):
#         kopaytma = kopaytma * i
#         return kopaytma
# print(kopaytma(5))

# def bosh_harf_top(matn):
#     # bosh_harf = 0
#     bosh = []
#     for katta in matn:
#         if katta.isupper():
#             bosh.append(katta)
#             # bosh_harf += 1
#     # return bosh_harf
#     return bosh
# print(bosh_harf_top("Salom Qalaysiz Yaxshimisiz"))

# royhat = [25 , 46 , 58 , 94]
# def eng_kichik_top():
#     eng_kichik = min(royhat)
#     return eng_kichik
# print(kichik_top)

# def sozlar_sonini_top(matn):
#     bolakla = matn.split()
#     uzunlik = len(bolakla)
#     return uzunlik
# print(sozlar_sonini_top("salom dunyo meni kut"))

# def harf_sonin_top(matn):
#     uzunlik = len(matn)
#     return uzunlik
# print(harf_sonin_top("salom qalaysiz")) 

# def teskari_soz(matn):
#     teskari = matn[::-1]
#     return teskari
# print(teskari_soz("salom salom"))

# def tubligini_aniqla(son):
#     boluvchilari_soni = 0
#     for i in range(1 , son+1):
#         if son%i == 0:
#             boluvchilari_soni += 1
#     if boluvchilari_soni == 2:
#         return f"{son} tub son"
#     else:
#         return f"{son} murakkab son"
# print(tubligini_aniqla(13))

# def kata_qil(matn):
#     txt = matn.upper()
#     return txt
# print(kata_qil("hello"))

# def kichik_qil(matn):
#     txt = matn.lower()
#     return txt
# print(kichik_qil("HELLO"))

# def unlilarni_yoq_qil(matn):
#     unli = "a" , "e" , "u " , "i" , "o" , "A" , "E" , "I" , "O" , "U"
#     yoqotish = matn.replace(unli , "")
#     return yoqotish
# print(unlilarni_yoq_qil("salom hammmaga qalaysiz"))

# def kichik_qil(matn):
#     txt = matn.title()
#     return txt
# print(kichik_qil("HELLO"))

# def palindrome_top(son):
#     if son%11 == 0:
#         return f"{son} palindrom"
#     else:
#         return f"{son} palindrom emas"
# print(palindrome_top(99))
# print(palindrome_top(18))

# def ekub_top(a , b):
#     boluvchi = []
#     eng_kichik = min(a , b)
#     for i in range(1 , eng_kichik+1):
#         if a%i == 0 and b%i == 0:
#             boluvchi.append(i)
#         ekub = max(boluvchi)
#     return f"{a , b} sonlarining ekubi {ekub}"
# print(ekub_top(5 , 15))
# print(ekub_top(6 , 9))

# def palindrome_top(matn):
#     if matn[::-1] == matn:
#         return f"{matn} palindrom"
#     else:
#         return f"{matn} palindrom emas"
# print(palindrome_top("salom"))
# print(palindrome_top("ikki"))

# def soz_sana(list):
#     sana = len(list)
#     return sana
# royxat = ["salom" , "mening" , "ismim" , "sevinchoy"]
# print(soz_sana(royxat))

# def string_qil(list):
#     jamlash = " ".join(royxat)
#     return jamlash
# royxat = ["salom" , "mening" , "ismim" , "sevinchoy"]
# print(string_qil(royxat))

# def tartibla(list):
#    list.sort()
#    print(list)
# sonlar = [5 , 9 , 10 , 90 , 50 , 20 , 2 , 3 , 4 , 6]
# tartibla(sonlar)

# def juftlarni_yig(list):
#     juftlar = []
#     for i in list:
#         if i%2 == 0:
#             juftlar.append(i)
#     return juftlar
# sonlar = [1 , 2 , 3 , 4 , 4 , 5 , 6 , 7 , 8 , 9 , 10]
# print(juftlarni_yig(sonlar))

# def manfiy_yig(list):
#     manfiy = []
#     for i in list:
#         if i < 0:
#             manfiy.append(i)
#     return manfiy
# sonlar = [-1 , 5 , -5 , -10 , 8 , 7 , 56 , -6 , -8]
# print(manfiy_yig(sonlar))

# def daraja_hisobla(a , b):
#     daraja = a**b
#     return daraja
# print(daraja_hisobla(2 , 3))

# def teskari_qil(list):
#     teskari = list[::-1]
#     return teskari
# royxat = ["salom" , "mening" , "ismim" , "sevinchoy"]
# print(teskari_qil(royxat))

# def yil_aniqla(yil):
#     if (yil%4 == 0 and yil%100!=0) or yil%400 == 0:
#         return f"{yil}-yil kabisa yili"
#     else:
#         return f"{yil}-yil kabisa yili emas"
# print(yil_aniqla(2024))
# print(yil_aniqla(2000))
# print(yil_aniqla(2026))
# print(yil_aniqla(2027))
# print(yil_aniqla(2028))

# def kavadrat_top(list):
#     kvadrati = []
#     for i in list:
#         kvadrat = i**2
#         kvadrati.append(kvadrat)
#     return kvadrati
# sonlar = [2 , 3 , 4]
# print(kvadrat_top(sonlar))

# def daraja_top(list):
#     daraja= []
#     for i in list:
#         kubi = i**3
#         daraja.append(kubi)
#     return daraja
# sonlar = [2 , 3 , 4]
# print(daraja_top(sonlar))

