lab = input("Введите 25 символов лабиринта: ")
health = 100

lv= lab.count("л")  #ловушка 10
vr = lab.count("з")  #враг 50

damage = lv * 10 + vr * 50
remaining = health - damage
if remaining < 0:
    remaining = 0
hearts_health = remaining // 10
hearts_damage = damage // 10
result = "♥" * hearts_health + "♡" * hearts_damage
print("Здоровье: " ,result)