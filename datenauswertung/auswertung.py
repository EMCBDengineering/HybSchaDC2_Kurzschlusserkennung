from def_regressionsbereich import select_data_range
import numpy as np
import matplotlib.pyplot as plt

x = range(1000)
y = np.random.random(1000)

select_data_range(x, y, False)