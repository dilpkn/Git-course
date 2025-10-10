d = {}
count = {}

with open(r"D:\proga2\Python\progect1\textFile", 'r', encoding='utf-8') as inf:
    for line in inf:
        parts = line.strip().split("\t")
        if len(parts) >= 3:
            class_num = int(parts[0])
            height = int(parts[2])

            # Добавляем рост к сумме и увеличиваем счетчик
            if class_num not in d:
                d[class_num] = 0
                count[class_num] = 0

            d[class_num] += height
            count[class_num] += 1

# Вычисляем средний рост для каждого класса
for class_num in range(1, 12):  # классы от 1 до 11
    if class_num in d and count[class_num] > 0:
        average_height = d[class_num] / count[class_num]
        print(f"{class_num} {average_height}")
    else:
        print(f"{class_num} -")