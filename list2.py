# Методы списков
# print(dir([]))

lst = []

lst.append(1) # добавляет элемент
lst.append(2)
print(list)

for i in range (1, 11):
    lst.append(i)

lst2 = [11, 12]
# res = lst.extend(lst2)
# res = lst +lst2 + 13 - нельзя складывать список с числом
res = lst +lst2 +[13, 14]
print(res)
res.extend('Привет') # в отличие от "+" преобразовывает "на лету"
res.extend({1, 2, 3})
print(res)
print(f'Длина итогового списка - {len(res)}')

res.insert(2, 2.5)

# Срезы такие же, как для строки
print(res[:5]) # до пятого элемента

# Удаление
res.remove(2.5) # удаляет, если есть или выдает ошибку
print(res)

res.pop() # удаляет послений элемент и возращает его (или по индексу)