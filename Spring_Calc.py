import math
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# ks = spring rate
# kw = wheel rate
# kφf = roll rate front
# kφr = roll rate rear
# ms = sprung mass
# fs = sprung mass natural frequency
# mr = motion ratio =  wheel travel/spring travel ...... has to be ≥ 1
# kt = tire rate
# ay = lateral acceleration
# rg = φ/ay = roll gradient from ride springs
# w = vehicle weight
# h = C.G. to roll center vertical dist
# t = track width

# consider kw = 30 N/mm for front
#             = 35 N/mm for rear
# kt = 200 N/mm

kwf = np.linspace(25000, 35000, 20)
kt = 125000
msf = 67.2
mrf = np.linspace(1.3, 1.3, 1)

for mr in mrf:
    print('Motion ratio:', mr)
    fsf = (1 / (2 * math.pi)) * np.sqrt((kwf * kt) / ((kwf + kt) * msf))
    ksf = 4 * (math.pi * fsf * mr) ** 2 * msf
    kwfn = ksf / mr ** 2
    ratio = kwf / kwfn

    data = {'wheel rate': kwf, 'sprung mass natural frequency': fsf, 'spring rate': ksf, 'kwfn': kwfn, 'kw/kwfn': ratio}
    df = pd.DataFrame(data, columns=['wheel rate', 'sprung mass natural frequency', 'spring rate', 'kwfn', 'kw/kwfn'])
    print(df.to_string())
    df.to_csv('ResultFront.csv')
    plt.plot(kwf, ratio)
    plt.show()
    print('------------------')

kwr = np.linspace(30000, 40000, 20)
kt = 125000
msr = 92.8
mrr = np.linspace(1.25, 1.25, 1)
for mr in mrr:
    print('Motion ratio:', mr)
    fsr = (1 / (2 * math.pi)) * np.sqrt((kwr * kt) / ((kwr + kt) * msr))
    ksr = 4 * (math.pi * fsr * mr) ** 2 * msr
    kwrn = ksr / mr ** 2
    ratio = kwr / kwrn

    data = {'wheel rate': kwr, 'sprung mass natural frequency': fsr, 'spring rate': ksr, 'kwfn': kwrn, 'kw/kwfn': ratio}
    df = pd.DataFrame(data, columns=['wheel rate', 'sprung mass natural frequency', 'spring rate', 'kwfn', 'kw/kwfn'])
    print(df.to_string())
    df.to_csv('ResultRear.csv')
    plt.plot(kwf, ratio)
    plt.show()
    print('------------------')

# print('------------------------------------------------------------------------------')
tf = 1.276  # in m
tr = 1.206
w = 3200 # in N
h = 0.2 # in meter

kφf = (math.pi * tf ** 2 * kwfn) / (360) #Nm/deg_roll
kφr = (math.pi * tr ** 2 * kwrn) / (360) #Nm/deg_roll
φg = w*h/(kφf+kφr) # deg/g

data1 = {'fsf': fsf,'fsr':fsr, 'ksf': ksf,'ksr':ksr, 'kwf': kwfn,'kwr':kwrn,'kφf': kφf,'kφr':kφr,'φg': φg}
df1 = pd.DataFrame(data1, columns = ['fsf','fsr','ksf','ksr','kwf','kwr','kφf','kφr','φg'])
# print(df1.to_string())
df1.to_csv('TotalResult.csv')

# print('kφf',kφf,'\n\n','kφr',kφr,'\n')
# print(φg)
print('Results generated')
