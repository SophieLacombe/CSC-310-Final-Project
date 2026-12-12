import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import warnings
'''The below data exploration discovered that the dataset has no missing or duplicated entries. All columns except for date contain numbers (either integers or floats). The number of unique values in each column make sense based on the context of the dataset. Overall the data appears clean.'''

line = "-----------------------------------"

house_df = pd.read_csv("Housing.csv")

print(house_df)
print(line)
cols = house_df.columns.tolist()
print("Column names: " , cols)
print(line)
print("Missing values: \n" , house_df.isna().sum())
print(line)
print("Duplicated entries: " , house_df.duplicated().sum())
print(line)
print("Unique values: \n" , house_df.nunique())
print(line)
print("Data types: \n" , house_df.dtypes)

#Price Distribution Graph
plt.hist(house_df['price'], bins=30)
plt.xlabel("Price")
plt.ylabel("Number of Houses")
plt.title("Distribution of House Prices")
plt.show()

from statsmodels.stats.outliers_influence import variance_inflation_factor

X = house_df.drop(columns=['price', 'id', 'date'])

#Some of the features are highly correlated and achieve very high VIF scores; a warning related to this is displayed in the terminal. The multicollinearity will be addressed and the warning is not needed, so it will be suppressed for a cleaner terminal output.
warnings.filterwarnings("ignore")

vif_data = pd.DataFrame()
vif_data["Feature"] = X.columns
vif_data["VIF"] = [
    variance_inflation_factor(X.values, i)
    for i in range(X.shape[1])
]

print(line)
print("Variance inflation factors (with sqft_above):")
print(vif_data.sort_values("VIF", ascending=False))

X = X.drop(columns = ['sqft_above'])

vif_data = pd.DataFrame()
vif_data["Feature"] = X.columns
vif_data["VIF"] = [
    variance_inflation_factor(X.values, i)
    for i in range(X.shape[1])
]
print(line)
print("Varience inflation factors (without sqft_above):")

print(vif_data.sort_values("VIF", ascending=False))


#Correlation matrix
print(line)
print("High correlations:")
corr_matrix = house_df.corr(numeric_only=True).abs()

upper = corr_matrix.where(
    np.triu(np.ones(corr_matrix.shape), k=1).astype(bool)
)

for col in upper.columns:
    for row in upper.index:
        corr = upper.loc[row, col]

        if corr > 0.7:
            print(f"{row:20} {col:20} {corr:.3f}")