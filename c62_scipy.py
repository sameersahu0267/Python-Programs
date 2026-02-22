from scipy import stats as st
from scipy.stats import pearsonr

data = [10,20,30,40]

mn = st.tmean(data)
print("Mean is ",mn)

zsc = st.zscore(data)
print(zsc)
