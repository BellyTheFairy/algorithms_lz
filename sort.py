import random
list = []    #создаём список
cn=0    #создаём переменную-счетчик
a = 0

for i in range(100):    #добавляем в конец списка 100 рандомных элементов
    list.append(random.randint(0, 1000000))
    
print('Исходный список: ', list)

list1 = list.copy()    #создаем копию списка

for i in range(99):     #выполняем сортировку пузырьком
  for j in range (99-i):
    cn += 1
    if list1[i] < list1[i+1]:
      list1[i], list1[i+1] = list1[i+1], list1[i]
  print('Список: ', list1)
  
print('Отсортированный список: ', list1)    #выводим список и количество сравнений
print('Количество сравнений:', cn)

for i in range(99):     #выполняем сортировку выбором
  m = a
  for i in range(a + 1, 100):
     cn += 1
     if list1[i] > list1[m]:
      m = i
  list1[a], list1[m] = list1[m], list1[a]
  print('Список: ', list1)    
  
print('Отсортированный список: ', list1)    #выводим список и количество сравнений
print('Количество сравнений:', cn)
