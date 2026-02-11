print('hello world')

import numpy as np

x = np.linspace(-6, 6, 1000)
y = np.sin(x)

import pylab as pl

pl.plot(x, y, 'r--')
pl.show()
