import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv("C:\\Users\\VARSHINI\\Downloads\\Airline_Delay_Cause.csv")

df.head()
df.info()
df.describe()
df.isnull().sum()
#weather delay
sns.barplot(x="Cause", y="weather_delay", data=df)
plt.show()
#delayhous versus airline
sns.barplot(x="delay_hours", y="Airline", data=df)
plt.show()
#Monthwise delays
sns.histplot(x="Month", y="delay_hours", data=df)
plt.show()


