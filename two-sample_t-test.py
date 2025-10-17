'''
You want to know if Branch A and Branch B have different average customer satisfaction.
The two-sample t-test compares the means of two independent groups.
If the p-value < 0.05, the difference in satisfaction scores is statistically significant —
meaning one branch is truly performing differently, not just by chance.
'''
import numpy as np  
from scipy import stats  

# Sample sizes
N1, N2 = 30, 28  

# Generate random customer satisfaction scores (out of 100)
# Branch A - mean = 85, std = 4
branch_A = np.random.randn(N1) * 4 + 85  

# Branch B - mean = 80, std = 4
branch_B = np.random.randn(N2) * 4 + 80  

# Perform independent two-sample t-test (Welch’s by default)
t_stat, p_val = stats.ttest_ind(branch_A, branch_B, equal_var=False)  

print("t-statistic =", t_stat)  
print("p-value =", p_val)