import os
from sympy import *
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1 ЗАДАНИЕ Работа с Пинчуком Иваном Геннадиевичем
secretik = os.environ["S1_Markin"]
print(secretik)

s1 = os.environ["S1_Markin"]
s2 = os.environ["S2_Markin"]
s3 = os.environ["S3_Markin"]
print(s1, s2, s3, end="\n")


# 2 ЗАДАНИЕ Работа со Смичек Евгением Артёмовичем
# ВАРИАНТ 3
k, T, C, L = symbols("k T C L")

# Линейный способ
C_ost = 1000000
Am_lst = []
C_ost_lst = []
for i in range(7):
    Am = (C - L) / T
    C_ost -= Am.subs({C: 1000000, T: 15, L: 0})
    Am_lst.append(round(Am.subs({C: 1000000, T: 15, L: 0}), 2))
    C_ost_lst.append(round(C_ost, 2))
print("Am_lst = ", Am_lst)
print("C_ost_lst = ", C_ost_lst)

# Способ уменьшающего остатка
Aj = 0
C_ost = 1000000
Am_lst_2 = []
C_ost_lst_2 = []
for i in range(15):
    Am = k * 1 / T * (C - Aj)
    C_ost -= Am.subs({C: 1000000, T: 15, k: 2})
    Am_lst_2.append(round(Am.subs({C: 1000000, T: 15, k: 2}), 2))
    Aj += Am
    C_ost_lst_2.append(round(C_ost, 2))
print("Am_lst_2:", Am_lst_2)
print("C_ost_lst_2:", C_ost_lst_2)

# Контейнер табличного вывода
Y = range(1, 16)
table1 = list(zip(Y, C_ost_lst, Am_lst))
table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))
tframe1 = pd.DataFrame(table1, columns=["Y", "C_ost_lst", "Am_lst"])
tframe2 = pd.DataFrame(table2, columns=["Y", "C_ost_lst_2", "Am_lst_2"])
print(tframe1)
print(tframe2)

# Контейнер визуализации
plt.plot(tframe1["Y"], tframe1["C_ost_lst"], label="Am")
plt.savefig("chart1_lr3.png")
plt.plot(tframe2["Y"], tframe2["C_ost_lst_2"], label="Am2")
plt.savefig("chart2_lr3.png")

vals = Am_lst
labels = [str(x) for x in range(1, 16)]
explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
fig, ax = plt.subplots()
ax.pie(
    vals,
    labels=labels,
    autopct="%1.1f%%",
    shadow=True,
    explode=explode,
    wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
    rotatelabels=True,
)
ax.axis("equal")
plt.savefig("chart3_lr3.png")

vals = Am_lst_2
labels = [str(x) for x in range(1, 16)]
explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
fig, ax = plt.subplots()
ax.pie(
    vals,
    labels=labels,
    autopct="%1.1f%%",
    shadow=True,
    explode=explode,
    wedgeprops={"lw": 1, "ls": "--", "edgecolor": "k"},
    rotatelabels=True,
)
ax.axis("equal")
plt.savefig("chart4_lr3.png")

plt.figure()
table1 = list(zip(Y, Am_lst))
table2 = list(zip(Y, Am_lst_2))
tframe_am = pd.DataFrame(table1, columns=["Y", "Am_lst"])
plt.bar(
    tframe1["Y"], tframe1["Am_lst"]
)  # что здесь происходит? Здесь происходит построение графика столбчатой диаграммы

# как проверяющий, добавлю, что метод bar() принимает на вход два аргумента: первый - это значения по оси X, второй - значения по оси Y
# оценка 4/5
plt.savefig("chart5_lr3.png")
plt.figure()
table1 = list(zip(Y, Am_lst))
table2 = list(zip(Y, Am_lst_2))
tframe2_am = pd.DataFrame(table2, columns=["Y", "Am_lst_2"])
plt.bar(tframe2["Y"], tframe2["Am_lst_2"])
plt.savefig("chart6_lr3.png")


# ПУЛЯ 100/100


# Проверил студент 3-го курса Факультета Комплексной Безопасности Топливно-Энергетического Комплекса: Смичек Евгений Артёмович


# добавление изменений в рамках задания для изменения гита