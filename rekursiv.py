# def sonlar(son):
#     if son == 100:
#         return
#     print(son)
#     sonlar(son+1)
# sonlar(1)

# def factorial(n):
#     if n == 1:
#         return 1
#     else:
#         return factorial(n-1)*n
# print(factorial(5))

# def sonlar(son):
#     if son == 0:
#         return
#     print(son)
#     sonlar(son-1)
# sonlar(20)

# def fibonacci(son):
#     if son==1 or son==2:
#         return 1
#     else:
#         return fibonacci(son-1) + fibonacci(son-2)
# for i in range(1 , 9):
#     print(fibonacci(i))

# def summa_hisobla(royhat):
#     if len(royhat) == 0:
#         return 0
#     else:
#         return royhat[0]+summa_hisobla(royhat[1:])
# print(summa_hisobla([10 , 20]))

# def sozlar(matn):
#     if matn == 0:
#         return 
#     print(matn[:-1])
#     sozlar(matn-1)
# sozlar("salom")

#1
# def factorial(n):
#     if n == 1:
#         return 1
#     else:
#         return factorial(n-1)*n
# print(factorial(5))

#2
# def fibonacci(son):
#     if son==1 or son==2:
#         return 1
#     else:
#         return fibonacci(son-1) + fibonacci(son-2)
# for i in range(1 , 9):
#     print(fibonacci(i))

#3
# def hisobla(n):
#     if n < 10:
#         return n
#     else:
#         return n%10 + hisobla(n//10)
# print(hisobla(45))

#4
# def oxirgi(n):
#     if n < 10:
#         return n
#     else:
#        return n%10
# print(oxirgi(69)) 

#5
# def son_raqami(n):
#     if n == 0:
#         return 0
#     else:
#         return 1 + son_raqami(n//10)
# print(son_raqami(69))

#6
# def teskari_qil(matn):
#     if len(matn) == 0:
#         return " "
#     else:
#         return matn[-1] + teskari_qil(matn[:-1])
# print(teskari_qil("salom"))

#7
# def royxat_yigindisi(royhat):
#     if len(royhat) == 0:
#         return 0
#     else:
#         return royhat[0] + royxat_yigindisi(royhat[1:])
# print(royxat_yigindisi([10,20,30,40]))

#8
# def max_find(sonlar):
#     if len(sonlar) == 0:
#         return 0
#     else:
#         eng_katta = max_find(sonlar[1:])
#         if sonlar[0] > eng_katta:
#             return sonlar[0]
#         else:
#             return eng_katta
# print(max_find([10,20,30,40,50,100]))

#9
