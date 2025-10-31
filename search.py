numb = int(input('Привет! Введи число от 1 до 100, которое хочешь найти? '))
list = list(range(1, 101))     #создаем список
a, b = 0, 0 

if_a = True    #переменные для циклов поиска
if_b = True
cn1 = 0   #счетчики для поиска
cn2 = 0

for i in range(0, len(list)):   #цикл
  cn1 += 1
  if list[i] == numb:    #если элемент равен заданному
      a = i
      if_a = False
      break

left = 0        #начальное значение
right = len(list)     #конечное значение

while if_a:
  for i in range(0, len(list)):     #начало бинарного поиска
    m += 1
    mid = int((left + right) // 2)       #делит список на два
    
    if list[mid] == numb:    #если искомое находиться в середине
      b = mid
      if_a = False
      break
  
    elif list[mid] > list:     #если заданное значение в левой части
        right = mid 
        
    else:               #если в правой части
        left = mid 
    if_a = False

if if_b == False and if_a == False:    #если есть значение
  print('Индекс элемента: ',  b, '/', a)
  print('Количество сравнений в линейном поиске:', cn)
  print('Количество сравнений в бинарном поиске:', m)

if if_b == True:    #если нет значения
  print('Неверное значение')
if if_a == True:
  print('Неверное значение')