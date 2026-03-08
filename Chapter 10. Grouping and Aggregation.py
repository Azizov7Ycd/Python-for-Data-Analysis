# Importing the necessary libraries
import pandas as pd
import numpy as np
from io import StringIO
from pathlib import Path
import statsmodels.api as sm
# Grouping of data
df=pd.DataFrame({"key1" : ["a", "a", None, "b", "b", "a", None],"key2" : pd.Series([1, 2, 1, 2, 1, None, 1], dtype="Int64"),"data1":np.random.standard_normal(7),"data2":np.random.standard_normal(7)})
# Computing the mean of data1 column using keys in key1 column 
grouped=df['data1'].groupby(df['key1'])
# Using groupby to group based on the certain label 
# We can call different methods on groupby object for example mean method
grouped.mean()
# Passing multiple keys to groupby method=> now series with hieararchical indexing of the unique key observed
group2=df['data1'].groupby([df['key1'],df['key2']]).mean()
# the resulting Series has hierarchical indexing for the keys observed
group2.unstack()
# The grouping keys are not necessary Series but could be arrays of the right length instead
states = np.array(["OH", "CA", "CA", "OH", "OH", "CA", "OH"])
years=[2005, 2005, 2006, 2005, 2006, 2005, 2006]
gr=df.groupby([states,years])
# Yet frequently the grouping key is in the same df as information we need to retrieve
df.groupby(["key2","key1"]).mean()
# .size() method would return the group sizes
df.groupby('key1').size()
# missing values are excluded by default; if passing dropna=False these values are kept
df.groupby("key1",dropna=False).size()
df.groupby(["key1","key2"],dropna=False).size()
# .count() computes the number of non-null values in each group
df.groupby(["key1"]).count()

# GroupBy object supports iteration returning the group's name and a chunk of data
for name,data in df.groupby("key1"):
    print(name)
    print(data)
# in case of multiple keys the first element in the tuple would be a tuple of key values
for (k1,k2),data in df.groupby(["key1","key2"]):
    print((k1,k2))
    print(data)
# one could compute a dictionary using the groupby iteration 
d_d={group:dat for group,dat in df.groupby('key1')}
d_d["a"]  # retrieving the value by the key 
# by default grouping along the index axis but grouping along the columns axis is possible as well
grouped=df.groupby({'key1':'key','key2':'key','data1':'data','data2':'data'},axis="columns")
for group_keys,group_values in grouped:
    print(group_keys)
    print(group_values)
# Attributing a column name to groupby object is a convenient way of grouping along the column
df.groupby('key1')[['data1']]
df.groupby(['key1'])[['data2']].mean()  # computing mean values of data2 based on key1 column 
# returned is a grouped dataframe if a list is passed
# if a single column name is passed grouped Series is returned
df.groupby('key1')['data1']
df.groupby('key1')['data1'].mean()
# Grouping by non-arrays
people=pd.DataFrame(np.random.standard_normal((5,5)),columns=list("abcde"),index=["Joe", "Steve", "Wanda", "Jill", "Trey"])
# adding np.nan values
people.iloc[2,[1,2]]=np.nan 
# Mapping certain values to the columns
mapping = {"a": "red", "b": "red", "c": "blue","d": "blue", "e": "red", "f" : "orange"}
by_mapping=people.groupby(mapping,axis="columns")
by_mapping.sum()  # mapping along columns; passing unused key is also acceptable 
# Analogous operations can be conducted on Series instead of a dictionary 
map_ser=pd.Series(mapping)
# grouping by pandas Series and summing values correspoding to Series's values
people.groupby(map_ser,axis="columns").count()
# Functions can be passed to groupny method as well
people.groupby(len).sum()  # The function is then applied to each row's index
# it is possible to pass both arrays and functions to groupby function
key_list = ["one", "one", "one", "two", "two"]
people.groupby([len, key_list]).min()  # grouping values based on the length of values in key_list
# grouping by index levels
columns=pd.MultiIndex.from_arrays([["US", "US", "US", "JP", "JP"],[1, 3, 5, 1, 3]],names=["cty", "tenor"])
hier_df=pd.DataFrame(np.random.standard_normal((4,5)),columns=columns)
hier_df  # returning a dataframe
# by passing the level keyword the level to group by can be specified
hier_df.groupby(level="tenor",axis="columns").sum()
# summing up the values for each tenor

# Aggregation functions: var,std,mean,min,max,sum,count etc
grouped=df.groupby("key2")# looking at two smallest values
grouped['data1'].nsmallest(2)
# using agg alias a custom function can be passed to an array 
def peak_to_peak(arr):
    return arr.max()-arr.min()
grouped['data1'].agg(peak_to_peak)   
# describe method also works on the group object
grouped.describe()
# Looking at a dataframe about tips
path_tips=Path(r"C:\Users\User\Downloads\tips.csv")
tips=pd.read_csv(path_tips)
tips.tail()
# adding column showing tip percentage in a total bill
tips['tip_pct']=tips['tip']/tips['total_bill']
tips.head() 
# It is also possible to apply different aggregation functions on different columns
# Grouping tips dataframe by day and smoker
grouped_pct=tips.groupby(['day','smoker'])['tip_pct']
# Computing the mean for each category; passing the value to .agg as a string
grouped_pct.agg("mean")
# One could pass function names as a list=> returned is then a datframe with functions as columns
grouped_pct.agg(["mean","std",peak_to_peak])
# List of uples can be passed to agg function as well if so the fist name would be used as the column name
grouped_pct.agg([("average","mean"),("std",np.std)])
# With df both functions to apply as well as the columns can be specified
functions = ["count", "mean", "max"]
grouped=tips.groupby(['day','smoker'])
res=grouped[['total_bill','tip_pct']].agg(functions) # selecting several columns from the groupedby object and calculating the statistics on them 
# The result is a dataframe with hierarchical column indexin 
res['tip_pct']
# A list of tuples with the custom names can be passed as well
ftuples=[("Average","mean"),("Variance",np.var)]
grouped[['total_bill','tip_pct']].agg(ftuples)
# If necessary to pass different columns to different functions dictionaries may be used
# Passing column and function(s) to apply 
grouped.agg({'total_bill':"sum",'tip':"max"}) 
grouped.agg({"tip_pct":["mean","min","max","std"],"size":"sum"})
# If it is necessary to avoid obtaining hierarchical index one could pass as_index=False to groupby function
tips.groupby(['smoker','day'],as_index=False).size()
# apply method: splits the object into pieces invokes called function onto each peace and then concatenates the peaces
def top(df,n=5,column='tip_pct'):
    return df.sort_values(column,ascending=False)[:n]
top(tips,n=6)
# grouping by smoker and applying the function 
tips.groupby("smoker").apply(top)
# If a function accepts multiple arguments these can be passed to .apply changing the default values in the function 
tips.groupby(['smoker','day']).apply(top,n=1,column='total_bill')
# calling describe on the groupby object
res=tips.groupby("smoker")['tip_pct'].describe()
# unstacking smoker index
res.unstack("smoker") #
# describe is a shortcut for
def f(group):
    return group.describe()
res_2=tips.groupby('smoker')['tip_pct'].apply(f)  # the result is the same
# By passing group_keys=False to groupby the index corresponding to grouping can be disabled
r3=tips.groupby(['smoker'],group_keys=False).apply(top)
# Quantile and Bucket Analysis
frame=pd.DataFrame({"data1":np.random.standard_normal(1000),"data2":np.random.standard_normal(1000)})
frame.head()
# spliting the data into quartiles
lab=['q1','q2','q3','q4']
quartiles=pd.cut(frame['data1'],4,labels=lab)
# The categorical object can be passed directly to the groupby function 
def get_stats(group):
    return pd.DataFrame({"min":group.min(),"max":group.max(),"count":group.count(),"mean":group.mean()})
# a function to be applied on each group=> returns a df with the groups statistics 
# the categorical object can be passed directly to groupby
grouped=frame.groupby(quartiles) 
# applying get_stats function to each group
grouped.apply(get_stats)
# More simple computation of the results
grouped.agg(['max','min','count','mean'])  
# The were equal length buckets; to compute equal size buckets qcuts can be used
# pd.qcut the number of values in each bin would be roughly the same; yet the interval width would be different 
quartiles_samp=pd.qcut(frame['data1'],4,labels=False) 
gr=frame.groupby(quartiles_samp) # grouping by quartiles 
gr.size()  # equal number of elements in each quartile
# applying get_statistics function to it 
gr.apply(get_stats)

# Filling the data using .fillna method
s=pd.Series(np.random.standard_normal(6))
s[::2]=np.nan  # assigning every second value to NA
# filling pd.Series using mean values
s.fillna(s.mean())  
# For groupwise imputation one way is to call fillna on each group separately 
states = ["Ohio", "New York", "Vermont", "Florida","Oregon", "Nevada", "California", "Idaho"]
group_key = ["East", "East", "East", "East","West", "West", "West", "West"]
# creating a Pandas series with states as index
s=pd.Series(np.random.standard_normal(8),index=states)
# Let's some data values in Series to be missing 
s[::2]=np.nan  
# Grouping the Series by the group_key list 
group=s.groupby(group_key)
# Printing statistics for each group
group.size()
group.count()
group.mean() # computing the mean values for each group 
# Filling the NA values using group means
def fill(group):
    return group.fillna(group.mean())
# Grouping the data and filling the missing values based on the mean value of each group
s.groupby(group_key).apply(fill)  
# Specifying fill values for each group sepaately 
fill_values={'East':1,'West':0.5}
# Filling the NA separately for each group
def fill_group(group):
    return group.fillna(fill_values[group.name])  # using the fact that each group has an internal attribute name
s.groupby(group_key).apply(fill_group)
# Random Sampling and Permutation 
# Constructing English style playing cards
suits = ["H", "S", "C", "D"]
card_val=(list(range(1,11))+[10]*4)*4
base_names=["A"]+list(range(1,11))+["J","K","Q"]
cards=[]
for suit in suits:
    cards.extend(str(num)+suit for num in base_names)    # Creating cards for each of 4 suits
deck=pd.Series(card_val,index=cards)
# creating random sampling for Monte Carlo simulations
deck.head(13)  # looking at the deck's head
# Function for random drawing certain number of cards
def draw(card,n=5):
    return card.sample(n)
# Getting 2 cards of each card suit 
def get_cards(card):
    return card[-1] # suit is the last symbol in each cards symbol 
# if grouping by get_cards the function would be applied to the df's index 
# grouping by suit; then random sampling 2 cards from each suit
deck.groupby(get_cards).apply(draw,2)
# if passing group_keys=False the external indices are going to be omitted
deck.groupby(get_cards,group_keys=False).apply(draw,2)
# Creating a simple dataframe
# df dataframe contains values in one column and the weights associated with them in the other 
df = pd.DataFrame({"category": ["a", "a", "a", "a","b", "b", "b", "b"],"data": np.random.standard_normal(8),"weights": np.random.uniform(size=8)})
# Calculating group-weighted average of a dataframe
grouped=df.groupby('category')
def weight_aver(group):
    return np.average(group["data"],weights=group["weights"])
wei=grouped.apply(weight_aver) 
# calculating weighted average of the other dataset 
p_stock=Path(r"C:\Users\User\Downloads\stock_px.csv")
close_px=pd.read_csv(p_stock,parse_dates=True,index_col=0)
close_px.info() # retrieving info from a dataframe
close_px.tail(4)
# creating a function which would compute correlation for each column with SPX
def spx_cor(group):
    return group.corrwith(group['SPX'])
# .pct_change() returns the percentage difference between previous and preceding rows
rets=close_px.pct_change().dropna() 
# creating a function which would return year from each datetime label 
def get_year(x):
    return x.year
by_year=rets.groupby(get_year)  # groups by year
by_year.apply(spx_cor)   # computing the correlation
# computing anual correlation between apple and microsoft
def corr_appl_micr(group):
    return group["AAPL"].corr(group["MSFT"])
# calculating by year correlation of two columns between each other 
by_year.apply(corr_appl_micr)
# Group-wise linear regression 
def regress(data, yvar=None, xvars=None):
    Y = data[yvar]
    X = data[xvars]
    X["intercept"] = 1.
    result = sm.OLS(Y, X).fit()
    return result.params
# applying the regress function onto by_year grouped object 
by_year.apply(regress,yvar="AAPL",xvars=['SPX'])
# transform method
df = pd.DataFrame({'key': ['a', 'b', 'c'] * 4,'value': np.arange(12.)})
# Grouping the means by key 
gr=df.groupby('key')['value']
gr.mean()  # calculating the mean value per category 
# replacing the dataframe value by average values grouped by key 
def group_mean(group):
    return group.mean()
gr.transform(group_mean) 
# for built-in aggregation function we can path string allias analogous to aggregate methods
gr.transform("mean")  # transforming grouped Series
# The output of the function must be of the same shape as passed object
def times_two(group):
    return group*2
gr.transform(times_two)  # transforming df by the multiplied values
gr.apply(times_two)  # obtaining equivalent result with transform and apply 
# analogously we can rank them in descending order for each group 
def get_rank(group):
    return group.rank(ascending=False)
gr.transform(get_rank)  # getting the rank of each the groups
# normalization function composed of simple aggregations
def normalize(x):
    return (x-x.mean())/x.std()
gr.transform(normalize)  # normalizing values for each group 
gr.apply(normalize)  # the same result is obtained with apply 
# The default aggregation function are also quite fast when used with transform 
gr.transform('mean') 
# unwrapped group operation 
normalized=(df['value']-gr.transform('mean'))/gr.transform('std')

# Looking at the tips dataframe
tips.head() 
# Creating a pivot_table based on day on smoker
g=tips.groupby(['day','smoker']) 
tips=tips.drop(columns=['time'])
# Creating a pivot table based on day and smoker the default aggregation type mean was applied
tips.pivot_table(index=['day','smoker']) 
# One could also specify the columns to compute the mean on 
tips.pivot_table(index=['day','smoker'],values=['total_bill','tip'])
# If passing margins=True we are augmenting the data via adding All column 
tips.pivot_table(index=['day','smoker'],values=['total_bill','tip'],columns=['time'],margins=True) 
# The other function instead of mean can be used to create a pivot table by passing aggfunc parameter
tips.pivot_table(index=["time","smoker"],columns=["day"],values="tip_pct",aggfunc=len,margins=True) 
# the fill_value can be passed for missing combinations 
tips.pivot_table(index=["time","size","smoker"],columns="day",values="tip_pct",fill_value=0,aggfunc=len) 
# Cross Tabulation
# Cross tabulation is a special case of pivot_table which computes the group frequencies
data = """Sample Nationality Handedness
.....: 1 USA Right-handed
.....: 2 Japan Left-handed
.....: 3 USA Right-handed
.....: 4 Japan Right-handed
.....: 5 Japan Left-handed
.....: 6 Japan Right-handed
.....: 7 USA Right-handed
.....: 8 USA Left-handed
.....: 9 Japan Right-handed
.....: 10 USA Right-handed"""
# Reading this table
df=pd.read_table(StringIO(data),sep="\s+")
df.head() 
# Employing cross-tabulation 
pd.crosstab(df['Nationality'],df['Handedness'],margins=True)
# First two arguments can be both an array or a list of arrays
pd.crosstab([tips['day'],tips['smoker']],tips["time"],margins=True) 