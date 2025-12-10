# TODO Найдите количество книг, которое можно разместить на дискете

v = 1.44
lists = 100
stroki = 50
symbol = 25
ves_1symbola = 4
ves_knigi = ves_1symbola*symbol*stroki*lists #Вес символов в книге(вес книги) в байтах
NUMBER = int (v*1024*1024/ves_knigi) #Количество книг, которые поместятся на диске
print("Количество книг, помещающихся на дискету:", NUMBER)
