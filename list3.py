# Список

stack = []

# stack.append('Простыня 1')
# ['Простыня 1', 'Простыня 2', 'Простыня 3', 'Простыня 4', 'Простыня 5']

for i in range(5):
    stack.append(f'Простыня {i + 1}')
print('Наполняем стэк: ')
print(stack)

for item in stack:
    print(item)

print('Удаляем стек: ')
while stack: # пока список не пустой
    print(stack.pop())

