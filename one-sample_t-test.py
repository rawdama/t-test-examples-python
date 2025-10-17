''''
A delivery company claims that their average delivery time is 30 minutes.
You collected 25 recent deliveries and found the average is around 32 minutes.
The one-sample t-test checks if this difference is statistically significant —
i.e., if deliveries are actually slower than claimed, not just by random chance.
'''
import numpy as np 
from scipy import stats
# Claimed average delivery time (in minutes)
mu = 30  

# Sample size (number of recent deliveries)
N1 = 25  

# Degrees of freedom  
dof = N1 - 1  

# Generate random delivery times with mean = 32 and standard deviation = 3
x = np.random.randn(N1) * 3 + 32  

# Perform one-sample t-test
t_stat, p_val = stats.ttest_1samp(a=x, popmean=mu)  

print("t-statistic =", t_stat)  
print("p-value =", p_val)
