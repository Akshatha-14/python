import numpy as np
import time
a=[1,2,3,4]*10000

start=time.time()
b=np.array(a)
start=time.time()
b1=b*2
print(time.time()-start)