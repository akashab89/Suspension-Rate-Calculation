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
# kt = 125 N/mm




fsf = np.linspace(2.8,3.2,20)
msf = 67.2
mrf = 1.3
kt = 125000
krf = (2*math.pi*fsf)**2 * msf

kwf = (krf * kt)/(kt - krf)
ksf = kwf*(mrf**2)
###############################################

fsr = np.linspace(2.5,3,20)
msr = 92.8
mrr = 1.25
kt = 125000
krr = (2*math.pi*fsr)**2 * msr

kwr = (krr * kt)/(kt - krr)
ksr = kwr*(mrr)**2
###############################################
tf = 1.276  # in m
tr = 1.206
w = 3200 # in N
h = 0.25 # in meter

kφf = (math.pi * tf ** 2 * kwf) / (360) #Nm/deg_roll
kφr = (math.pi * tr ** 2 * kwr) / (360) #Nm/deg_roll
φg = w*h/(kφf+kφr) # deg/g

data1 = {'fsf': fsf,'fsr':fsr, 'ksf': ksf,'ksr':ksr, 'kwf': kwf,'kwr':kwr,'kφf': kφf,'kφr':kφr,'φg': φg}
df1 = pd.DataFrame(data1, columns = ['fsf','fsr','ksf','ksr','kwf','kwr','kφf','kφr','φg'])
print(df1.to_string())
