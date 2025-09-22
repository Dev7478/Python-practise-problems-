import numpy as np
import matplotlib.pyplot as plt


x = np.arange(1,10,1)
y1 = np.arange(1,10,1)
y2 = (np.arange(1,10,1))**2


plt.plot(x, y1, label='O(n)')
plt.plot(x, y2, label='O(n^2)')
plt.xlabel('x')
plt.ylabel('y')
plt.title('O(n) vs O(n^2)')
plt.legend()
plt.show()
