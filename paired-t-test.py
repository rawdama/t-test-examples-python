'''
You want to test whether a training program actually improved employee productivity.
The same employees are measured before and after training — so the data are paired.
If the p-value < 0.05, you can conclude the training significantly increased performance,
not just due to random variation.
'''
import numpy as np  
from scipy import stats  

# Number of employees tested
N = 20  

# Generate productivity scores before and after training
before_training = np.random.randn(N) * 5 + 70   # mean ≈ 70
after_training  = before_training + np.random.randn(N) * 3 + 5  # mean ≈ 75

# Perform paired t-test
t_stat, p_val = stats.ttest_rel(before_training, after_training)  

print("t-statistic =", t_stat)  
print("p-value =", p_val)
