import os

print("Вводи структуру проекта построчно")
print("Папки заканчиваются на /")
print("Пустая строка — закончить ввод\n")

paths = []

while True:
    line = input("> ").strip()
    if not line:
        break
    paths.append(line)

for path in paths:
    if path.endswith("/"):
        # Папка
        os.makedirs(path, exist_ok=True)
    else:
        # Файл
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        if not os.path.exists(path):
            open(path, "w", encoding="utf-8").close()

print("\n✅ Структура успешно создана")
