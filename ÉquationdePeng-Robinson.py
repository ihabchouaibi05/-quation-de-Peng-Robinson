import numpy as np
Tc=405.4
Pc=1.1353*(10**7)
W=0.256
R=8.314
P=7*(10**5)
T=313.15
ac=0.45724*(((R**2)*(Tc**2))/Pc)
b=0.07780*((R*Tc)/Pc)
k=0.37464+1.54226*W-0.26992*(W**2)
a=ac*((1+k*(1-(T/Tc)**0.5))**2)
# P*(V**3)+(P*b-R*T)*(V**2)+((-3*P*(b**2))-(2*R*T*b)+a)*V+(P*(b**3)+R*T*(b**2)-a*b)=0
E= P
F=(P*b-R*T)
G=((-3*P*(b**2))-(2*R*T*b)+a)
H=(P*(b**3)+R*T*(b**2)-a*b)
coef=[E,F,G,H]
solutions=np.roots(coef)
print(solutions)