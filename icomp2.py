# Списочные выражения (list comprehension)

#lst = []

# for i in range(1, 11):
#     lst.append(i ** 2)
# Или
#lst = [i ** 2 for i in range(1, 11)]

#lst = [i for i in range(1, 101) if i % 2 == 0]

ip = "192.168.1.0"

lst = [int(i) for i in ip.split('.')]

#print(lst)
#print(help(print))

print(*lst, sep=', ')  # * - в print это или список или кортеж
 # Внести в виде строки в двойных кавычках через запятую "лето" "осень" "зима" "весна"'

s ='лето осень зима весна'
lst = s.split()
temp = [f'"{i}"' for i in s.split()]
lst = ', '.join(temp)
print(f'[{list}]')

print(s)
