import collections
import random

# """"
# 1․ Գրել ֆունկցիա (Ցելսիուսից Ֆարենհայթ կամ Ֆարենհայթից Ցելսիուս), որը․
#    - կստանա որպես արգումենտ 3 արժեք,
#      -- առաջինը՝ աստիճանը, կլինի positional-only արգումենտ,
#      -- երկրորդը՝ "c" կամ "f", այն տեսակն է, որը պետք է փոխվի, կլինի keyword-only արգումենտ,
#         default արժեքը կլինի "c",
#      -- երրորդը՝ "c" կամ "f", այն տեսակն է, որը պետք է վերածվի, կլինի keyword-only արգումենտ,
#         default արժեքը կլինի "f",
#    - կդարձնի ցելսիուսը ֆարենհայթ կամ ֆարենհայթը ցելսիուս և կվերադարձնի արժեքը։
# """
# def gradus(a, /, *, from_="c", to_="f"):
#     if from_ == to_ and from_ in ("c", "f"):
#         return a
#     elif from_ == "c" and to_ == "f":
#         f = a * 9 / 5 + 32
#         return f
#     elif from_ == "f" and to_ == "c":
#         c = (a - 32) * 5 / 9
#         return c
#     else:
#         raise ValueError("Invalid argument")
#
#
# print(gradus(20, from_="c", to_="f"))
# print(gradus(20, from_="f", to_="c"))
# print(gradus(20, from_="f", to_="f"))
# print(gradus(20, from_="f", to_="q"))


# """
# 2. Գրել զառ նետելու խաղի ծրագիր ֆունկցիայի միջոցով, որը․
#    - կպահի համակարգչի և խաղացողի հաշիվը,
#    - ցիկլի միջողոց՝
#      -- կկարդա խաղացողի կողմից մուտքագրված թիվը և կստուգի, որ այն լինի 1 - 6 սահմանում,
#      -- կգենեռացնի պատահական թիվ 1-6 սահմանում,
#      -- կորոշի, թե ով է հաղթողը և հաղթողի հաշիվը կավելացնի մեկով,
#    - խաղը ավարտվում է երբ համակարգչի կամ խաղացողիհաշիվը 5-ի է հասնում:
# """
# def game():
#     user_total = 0
#     computer_total = 0
#     while user_total < 5 and computer_total < 5:
#         user_choice = int(input("please enter your number 1-6: "))
#         if not 1 <= user_choice <= 6:
#             print("please enter your score 1-6: ")
#             continue
#         computer_choice = random.randint(1, 6)
#         print(f"Your number: {user_choice}, Computer number: {computer_choice}")
#         if user_choice > computer_choice:
#             user_total += 1
#             print(f"You win this round! Your total: {user_total}")
#         elif user_choice < computer_choice:
#             computer_total += 1
#             print(f"Computer wins this round! Computer total: {computer_total}")
#         else:
#             print("Draw! No points this round.")
#
#     print("You win!!! )))" if user_total > computer_total else "You loose (")
#
#     return f"Final score — You: {user_total}, Computer: {computer_total}"
#
#
# print(game())


# """"
# 3․ Գրել հետևյալ ծրագիրը․
#    - տրված բառարանը բաղկացած է տրանսպորտային միջոցներից և դրանց քաշից՝ կիլոգրամներով,
#    օրինակ՝ dict_1={"Sedan": 1500, "SUV": 2000,
#                    "Pickup": 2500, "Minivan": 1600,
#                    "Van": 2400, "Semi": 13600,
#                    "Bicycle": 12, "Motorcycle": 110},
#    - մեկ տողով կառուցեք 2 տոննայից ցածր և հավասար քաշ ունեցող մեքենաների անունների
#      ցուցակը որպես list՝ բոլորի անունները մեծատառ դարձնելով,
#    - տվյալ օրինակի դեպքում կտպի`
#      ['SEDAN', 'SUV', 'MINIVAN', 'BICYCLE', 'MOTORCYCLE']։
#
# """
# dict_1 = {"Sedan": 1500, "SUV": 2000,
#           "Pickup": 2500, "Minivan": 1600,
#           "Van": 2400, "Semi": 13600,
#           "Bicycle": 12, "Motorcycle": 110}
# result = [k.upper() for k, v in dict_1.items() if v <= 2000]
# print(result)


# def append_to_list(x, list_example=None):
#     if list_example is None:
#         list_example = []
#     list_example.append(x)
#     return list_example
#
# list_result_1 = append_to_list(1)
# print(list_result_1)
#
# list_result_3 = append_to_list(3, [])
# print(list_result_3)
#
# list_result_2 = append_to_list(2)
# print(list_result_2)


# # Ex 1
# def info(name, age):
#     return name, age
#
#
# print(info("Python", 35))


# # Ex 2
# def unique(lst: list|tuple) -> list:
#     """A Python function that takes a list and returns a new list with unique elements of the first list."""
#     # l = []
#     # for i in lst:
#     #     if i not in l:
#     #         l.append(i)
#     # return l
#     return list(dict.fromkeys(lst))
#
#
# l1 = [5, 4, 2, 5, 6, 3, 7, 1, 5, 2, 5, 5, 3, 5, 6]  # -> [5, 4, 2, 6, 3, 7]
# print(unique(l1))


# # Ex 3
# def is_prime(n: int) -> bool:
#     """
#     A function that takes a number as a parameter and check the number is prime or not.
#     """
#     if n < 2:
#         return False
#     for i in range(2, int(n ** 0.5) + 1):
#         if n % i == 0:
#             return False
#     return True
#
#
# # print(is_prime(15))
# print(*(i for i in range(1, 101) if is_prime(i)))


# # Ex 4
# t = """ Hello
# - Write a function_1 “is_vowel” that checks is a taken symbol as an argument vowel or not.
# - Write a function_2 “all_vowels” that will use function_1 and return all vowels from a taken string as an argument.
# - Write a function_3 “most_common_vowels” that will use function_1 or function_2 and
#                      will find the most common vowel of the taken string as an argument.
# """
#
# def is_vowel(s: str) -> bool:
#     """checks is a taken symbol as an argument vowel or not (a, e, o, u, i)"""
#     return s.lower() in {"a", "e", "o", "u", "i"}
#
#
# def all_vowels(text: str) -> list[str]:
#     """return all vowels from a taken string as an argument"""
#     return [i.lower() for i in text if is_vowel(i)]
#
#
# def most_common_vowels(text: str, n: int = 1) -> dict[str, int]:
#     """find the most common vowel of the taken string as an argument"""
#     lst = all_vowels(text)
#     # d = {}
#     # for i in lst:
#     #     if i in d:
#     #         d[i] += 1
#     #     else:
#     #         d[i] = 1
#     # val = max(d.values())
#     # res = {}
#     # for k, v in d.items():
#     #     if v == val:
#     #         res[k] = v
#     d = collections.Counter(lst)
#     res = d.most_common(n)
#     return dict(res)
#
#
# print(all_vowels(t))
# print(most_common_vowels(t, n=3))
#
#
# def convert_speed(mph):
#     """
#     Принимает скорость в милях в час (mph)
#     и возвращает кортеж (скорость в км/ч, скорость в м/с)
#     """
#     kmh = mph * 1.60934      # 1 миля = 1.60934 км
#     ms = mph * 0.44704       # 1 миля/час = 0.44704 м/с
#     return kmh, ms
#
#
# # === Пример использования ===
# mph = float(input("Введите скорость в милях в час: "))
# kmh, ms = convert_speed(mph)
#
# print(f"Скорость: {kmh:.2f} км/ч или {ms:.2f} м/с")


# mph = int(input("Mutqagreq aragutyunt@ mph "))
# kmh = mph * 1.6
# ms = mph * 0.44704
# print(f"{kmh} kmh, {ms} ms")

# lst = [3, 4, 5, 3, 7, 5, 8, 6, 9, 34, 76, 23, 57]
# lst1 = lst[::2]
# lst2 = lst[1::2]
# lst1mij = sum(lst1) / len(lst1)
# lst2mij = sum(lst2) / len(lst2)
# tuple1 = float(tuple(lst1mij))
# tuple2 = float(tuple(lst2mij))
# print(tuple1, tuple2)

# lst = [3, 4, 5, 3, 7, 5, 8, 6, 9, 34, 76, 23, 57]
# lst1 = lst[::2]
# lst2 = lst[1::2]
# tuple1 = tuple(lst1)
# tuple2 = tuple(lst2)
# tuple1mij = sum(tuple1) / len(tuple1)
# tuple2mij = sum(tuple2) / len(tuple2)
# print(tuple1mij, tuple2mij)