# Дан список чисел, введенных с клавиатуры. Определить, сколько раз встречаются различные цифры.
# while True:
#     numbers = list(map(int, input("Введите числа через пробел: ").split()))
#     digit_count = {}
#
#     for num in numbers:
#         for digit in str(abs(num)):
#             digit_count[digit] = digit_count.get(digit, 0) + 1
#
#     print("Встречаемость цифр:")
#     for digit, count in sorted(digit_count.items()):
#         print(f"Цифра {digit}: {count} раз(а)")
#     print()


# Даны два списка чисел, введенных с клавиатуры. Определить, сколько и каких чисел одновременно встречается в двух списках.
# while True:
#     list1 = list(map(int, input("Первый список чисел: ").split()))
#     list2 = list(map(int, input("Второй список чисел: ").split()))
#
#     set1 = set(list1)
#     set2 = set(list2)
#
#     common = set1 & set2
#
#     print(f"Одновременно встречаются {len(common)} чисел(а):")
#     print("Общие числа:", sorted(common))
#     print()


# Дан текст, состоящий из строк. Определить количество слов в тексте. Словом считается последовательность символов, слова разделены пробелом или символом конца строки. Используйте множества.
# while True:
#     print("Введите текст (пустая строка - закончить ввод):")
#     lines = []
#     while True:
#         line = input()
#         if line == "":
#             break
#         lines.append(line)
#
#     text = " ".join(lines)
#     words = text.split()
#
#     unique_words = set(words)
#
#     print(f"Всего слов: {len(words)}")
#     print(f"Уникальных слов: {len(unique_words)}")
#     print(f"Различные слова: {sorted(unique_words)}")
#     print()


# Каждый из некоторого множества школьников некоторой школы знает некоторое количество языков.
# Нужно определить сколько языков знают все школьники, и сколько языков знает хотя бы один из школьников.
# В первой строке задано количество школьников. Для каждого из школьников сперва записано количество языков, которое он знает, а затем - названия языков, по одному в строке.
# # Ввод количества школьников
# print("Введите количество школьников:")
# n = int(input())
#
# all_languages = None
# any_languages = set()
#
# for i in range(n):
#     print(f"\n--- Школьник {i + 1} ---")
#     print("Сколько языков знает этот школьник?")
#     count = int(input())
#     languages = set()
#
#     print("Введите названия языков (по одному в строке):")
#     for j in range(count):
#         lang = input()
#         languages.add(lang)
#
#     # Пересечение для языков, которые знают все
#     if all_languages is None:
#         all_languages = languages.copy()
#     else:
#         all_languages &= languages
#
#     # Объединение для языков, которые знает хотя бы один
#     any_languages |= languages
#
# # Вывод результатов
# print("\n" + "=" * 40)
# print("РЕЗУЛЬТАТ:")
# print()
#
# # Языки, которые знают ВСЕ школьники
# print(len(all_languages))
# for lang in sorted(all_languages):
#     print(lang)
#
# # Языки, которые знает ХОТЯ БЫ ОДИН школьник
# print(len(any_languages))
# for lang in sorted(any_languages):
#     print(lang)


# Даны два множества чисел. Выведите третье, состоящее из элементов первого и элементов второго множества, которых нет в первом.
# print("Введите элементы первого множества (через пробел):")
# set1 = set(map(int, input().split()))
#
# print("Введите элементы второго множества (через пробел):")
# set2 = set(map(int, input().split()))
#
# only_in_second = set2 - set1
#
# result = set1 | only_in_second
#
# print("Результат:")
# print(*sorted(result))


# Дан текст, состоящий из количества строк текста и самого текста. Вывести на экран построчно каждое слово и сколько раз оно встречается в тексте. Для реализации используйте словари.
# n = int(input())
#
# word_count = {}
#
# for i in range(n):
#     line = input()
#     words = line.split()
#     for word in words:
#         if word in word_count:
#             word_count[word] += 1
#         else:
#             word_count[word] = 1
#
# for word, count in word_count.items():
#     print(word, count)


# Дан текст, состоящий из количества строк текста и самого текста. Вывести на экран самое длинное слово. Для реализации используйте словари.
# n = int(input())
#
# word_length = {}
#
# for i in range(n):
#     line = input()
#     words = line.split()
#     for word in words:
#         word_length[word] = len(word)
#
# max_length = 0
# longest_word = ""
#
# for word, length in word_length.items():
#     if length > max_length:
#         max_length = length
#         longest_word = word
#
# print(longest_word)


# Дан текст, состоящий из количества строк текста и самого текста. Вывести на экран слово, которое встречается в тексте чаще всего. Для реализации используйте словари.
# n = int(input())
#
# word_count = {}
#
# for i in range(n):
#     line = input()
#     words = line.split()
#     for word in words:
#         if word in word_count:
#             word_count[word] += 1
#         else:
#             word_count[word] = 1
#
# max_count = 0
# most_frequent_word = ""
#
# for word, count in word_count.items():
#     if count > max_count:
#         max_count = count
#         most_frequent_word = word
#
# print(most_frequent_word)


# Имеются данные о продажах спортивного интернет-магазина. Каждая строка представлена записью ФИО покупателя[пробел]наименование товара[пробел]Количество товара.
# Выведите список всех покупателей, в котором для каждого покупателя подсчитайте количество приобретенных им единиц каждого вида товаров.
# print("Введите количество записей:")
# n = int(input())
#
# sales = {}
#
# print("Введите записи (ФИО товар количество):")
# for i in range(n):
#     line = input().split()
#     name = line[0]
#     product = line[1]
#     quantity = int(line[2])
#
#     if name not in sales:
#         sales[name] = {}
#
#     if product not in sales[name]:
#         sales[name][product] = 0
#
#     sales[name][product] += quantity
#
# print("\nРезультат:")
# for name in sorted(sales.keys()):
#     print(f"{name}:")
#     for product in sorted(sales[name].keys()):
#         print(f"{product} {sales[name][product]}")


# Имеется список областей России и городов, относящихся к области. Определить, к какой области относится город.
# print("Введите количество областей:")
# n = int(input())
#
# city_to_region = {}
#
# print("Введите области в формате: Название области: город1, город2, ...")
# for i in range(n):
#     line = input()
#     parts = line.split(": ")
#     region = parts[0]
#     cities = parts[1].split(", ")
#     for city in cities:
#         city_to_region[city] = region
#
# print("Введите количество городов для поиска:")
# m = int(input())
#
# print("Введите города:")
# for i in range(m):
#     city = input()
#     print(city_to_region[city])