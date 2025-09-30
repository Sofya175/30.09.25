# Методы строки solit
# Solit
s = 'один два три'
lst = s.split(' ')
lst = s.split() # все пустые промежутки считает как один
print(list)

ip = '192.168.0.1'
d = ip.split('.')
print(d)

# Join
s = 'собака'
lst = list(s)
lst[1] = 'о'
s = ''.join(lst)
print(s)

s = 'однажды   в   студеную    зимнюю    пору'
print(' '.join(s.split())) # Убрать все пробелы

name = 'Д  м и т р и й'
print(''.join(name.split())) # Убрать все пробелы