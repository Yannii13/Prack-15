lab = input("Введите 25 символов лабиринта: ")
index = lab.index("ф")
row = index // 5
col = index % 5
print(row)
print(col)