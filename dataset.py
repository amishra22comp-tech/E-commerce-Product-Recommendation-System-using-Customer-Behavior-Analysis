import pandas as pd 
# Load the datasets
oct_df = pd.read_csv("2019-Oct.csv")
nov_df = pd.read_csv("2019-Nov.csv")
dec_df = pd.read_csv("2019-Dec.csv")

# Merge the datasets
df = pd.concat([oct_df, nov_df, dec_df], ignore_index=True)

# Display the first five rows
print(df.head())

# Display dataset information
print(df.info())
