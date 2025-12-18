import numpy as np
P = 7000000
T = 313.15
Tc = 405.4
w = 0.256
R = 8.314
Pc = 1.1353 * 10**7
Tr = T/Tc
a_critique = 0.45724 * (R**2 * Tc**2)/Pc
b = (0.07780*R*Tc)/Pc
K = 0.37464 + (1.54226 * w) - (0.26992 * w**2)
Alpha = (1 + K * (1-Tr**0.5))**2
a = a_critique * Alpha
print("La valeur de a_critique est :", a_critique)
print("La valeur de b est :", b)
print("La valeur de Tr est :", Tr)
print("La valeur de K est :", K)
print("La valeur de Alpha est :", Alpha)
print("La valeur de a est :", a)
#P*Vm**3 + ((P*b)-(R*T))*Vm**2 + (-(3*P*b)-(2*R*T*b)+a)*Vm + ((P*b**3)+(R*T*b**2)-(a*b)) = 0
Coefficients = [P, (P*b)-(R*T), -(3*P*b)-(2*R*T*b)+a, (P*b**3)+(R*T*b**2)-(a*b)]
Vm = np.roots(Coefficients)
print("les racines de Vm sont :", Vm)

