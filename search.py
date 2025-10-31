import random
numb = int(input('Привет! Введи число от 1 до 100, которое хочешь найти? '))
list = list(range(1, 101))     #создаем список
a, b = 0, 0 

if_a = True    #переменные для циклов поиска
if_b = True
cn1 = 0   #счетчики для поиска
cn2 = 0
m = 0

for i in range(1, 101):
  list.append(random.randint(1, 1000000))
print(list)

for i in range(0, len(list):   #цикл
  cn1 += 1
  if list[i] == numb:    #если элемент равен заданному
      a = i
      if_a = False
      break

list.sort()
left = 0        #начальное значение
right = len(list) - 1     #конечное значение

while left <= right:
  for i in range(0, len(list)):     #начало бинарного поиска
    m += 1
    mid = int((left + right) // 2)       #делит список на два
    
    if list[mid] == numb:    #если искомое находиться в середине
      b = mid
      if_a = False
      break
  
    elif list[mid] > numb:     #если заданное значение в левой части
        right = mid - 1
    
    else:               #если в правой части
        left = mid + 1
       if_a = False

if if_b == False or if_a == False:    #если есть значение
  print('Индекс элемента: ',  b, '/', a)
  print('Количество сравнений в линейном поиске:', cn)
  print('Количество сравнений в бинарном поиске:', m)

else:
  print('Неверное значение')
