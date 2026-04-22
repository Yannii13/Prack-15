lab = input("Введите 25 символов лабиринта: ")
pos_n = lab.find("н")
row_n = pos_n // 5
col_n = pos_n % 5

pos_f = lab.find("ф")
row_f = pos_f // 5
col_f = pos_f % 5

dis = abs(row_n - row_f) + abs(col_n - col_f)

# Вывод
print("Расстояние: ",dis)