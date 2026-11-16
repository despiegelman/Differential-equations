import math as mt
import numpy as np
import matplotlib.pyplot as plt

T = 5
a = -1/T
x0 = 1
t = 0
tstart = 0
tstop = 30
increment = 1

x = []
x = np.zeros(tstop+1)
t = np.arange(tstart, tstop+1, increment)

for k in range(tstop):
    x[k]=5*a*t[k]

plt.plot(t,x)
plt.title('Plotting Different Equation Solution')
plt.xlabel('t')
plt.ylabel('x(t)')
plt.grid()
plt.axis([0,50,0,300])
plt.show()