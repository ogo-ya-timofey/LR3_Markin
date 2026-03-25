from sympy import *
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


k, T, C, L = symbols('k T C L')

#1 пункт
C_ost = 100000
Am_lst = []
C_ost_lst = []
for i in range(5):
  Am = (C-L)/T
  C_ost -= Am.subs({C: 100000, T: 5, L: 0})
  Am_lst.append(round(Am.subs({C: 100000, T: 5, L: 0}), 2))
  C_ost_lst.append(round(C_ost, 2))
print('Am_lst = ', Am_lst)
print('C_ost_lst = ', C_ost_lst)

# 2 пункт
Aj=0
C_ost=100000
Am_lst_2=[]
C_ost_lst_2=[]
for i in range(5):
  Am = k * 1/T * (C - Aj)
  C_ost -= Am.subs({C:100000, T:5, k:2})
  Am_lst_2.append(round(Am.subs({C:100000, T:5, k:2}), 2))
  Aj += Am
  C_ost_lst_2.append(round(C_ost,2))
print('Am_lst_2:', Am_lst_2)
print('C_ost_lst_2:', C_ost_lst_2)

# 3 пункт
# линейный способ
C_ost = 30000
Am_lst = []
C_ost_lst = []
for i in range(8):
  Am = (C-L)/T
  C_ost -= Am.subs({C: 30000, T: 8, L: 0})
  Am_lst.append(round(Am.subs({C: 30000, T: 8, L: 0}), 2))
  C_ost_lst.append(round(C_ost, 2))
print('Am_lst = ', Am_lst)
print('C_ost_lst = ', C_ost_lst)

# способ уменьшающего остатка
Aj=0
C_ost=30000
Am_lst_2=[]
C_ost_lst_2=[]
for i in range(8):
  Am = k * 1/T * (C - Aj)
  C_ost -= Am.subs({C:30000, T:8, k:2})
  Am_lst_2.append(round(Am.subs({C:30000, T:8, k:2}), 2))
  Aj += Am
  C_ost_lst_2.append(round(C_ost,2))
print('Am_lst_2:', Am_lst_2)
print('C_ost_lst_2:', C_ost_lst_2)

# контейнер табличного вывода
Y = range(1, 9)
table1 = list(zip(Y, C_ost_lst, Am_lst))
table2 = list(zip(Y, C_ost_lst_2, Am_lst_2))
tframe1 = pd.DataFrame(table1, columns=['Y', 'C_ost_lst', 'Am_lst'])
tframe2 = pd.DataFrame(table2, columns=['Y', 'C_ost_lst_2', 'Am_lst_2'])
print(tframe1)
print(tframe2)

# контейнер визуализации
plt.plot(tframe1['Y'], tframe1['C_ost_lst'], label='Am')
plt.savefig('chart1.png')
plt.plot(tframe2['Y'], tframe2['C_ost_lst_2'], label='Am2')
plt.savefig('chart2.png')

vals = Am_lst
labels = [str(x) for x in range(1,9)]
explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
fig, ax = plt.subplots()
ax.pie(vals, labels=labels, autopct='%1.1f%%', shadow=True, explode=explode, wedgeprops={'lw':1, 'ls':'--', 'edgecolor':'k'}, rotatelabels=True)
ax.axis('equal')
plt.savefig('chart3.png')

vals = Am_lst_2
labels = [str(x) for x in range(1,9)]
explode = (0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1, 0.1)
fig, ax = plt.subplots()
ax.pie(vals, labels=labels, autopct='%1.1f%%', shadow=True, explode=explode, wedgeprops={'lw':1, 'ls':'--', 'edgecolor':'k'},
rotatelabels=True)
ax.axis('equal')
plt.savefig('chart4.png')

plt.figure()
table1 = list(zip(Y, Am_lst))
table2 = list(zip(Y, Am_lst_2))
tframe_am = pd.DataFrame(table1, columns=['Y', 'Am_lst'])
tframe2_am = pd.DataFrame(table2, columns=['Y', 'Am_lst_2'])
plt.bar(tframe1['Y'], tframe1['Am_lst'])
plt.savefig('chart5.png')
plt.bar(tframe2['Y'], tframe2['Am_lst_2'])
plt.savefig('chart6.png')