lab = input("Введите 25 символов лабиринта: ")
emoji = {
    "0": "⬜",
    "1": "⬛",
    "л": "🔷",
    "м": "🟡",
    "ф": "🟫",
    "з": "🐷",
    "н": "⭐"
}
for i in range(5):
    row = lab[i * 5:(i + 1) * 5]
    result = ""
    for ch in row:
        result = result + emoji[ch]

    print(result)