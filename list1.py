# Знакомство со списками
lst = list() # Пустой список
lst = [] # Пустой список (способ 2)

lst = [11, '27 '* 3, 43.4, 24, 5, 6] # аналог массива
print(lst)
lst[0] = 55
print(lst[0] + 1)
zero_lst = [0] * 10
print(zero_lst)
#-------------
from_1_10 = list(range(1, 11))
print(from_1_10)

s = {1, 2, 3}
s = list(s)
print(s[0])

#-----------------
num = [1,2,3,3,1,2,3,2,3,1,2]
num = set(num)
num = list(num)
print(num)

stryng = 'Python'
lst = list(stryng )
print(lst)

if 'P' in lst:
    print('Есть в списке ')
