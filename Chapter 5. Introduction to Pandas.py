# Importing necessary libraries
import pandas as pd
import numpy as np
import os
# Creating pandas series from a list 
ob=pd.Series([1,100,89,4])
ob.index # getting the index attribute of the object 
ob.array # getting the array attribute of an array 

# Index of the Pandas series may be specified while creating a series object 
ob2=pd.Series([1,7,-8,9], index=['a','b','c','d'])
ob2  # returning a Pandas series object 
ob2.index  # the index of the Pandas series
# In contrast to the Numpy arrays the index of the Pandas series can be used to select the objects and assign a new values for them 
ob2['a']  # returns the element 
ob2["d"]=-11  # assigning new element to the key 
ob2[['a','c','d']] # the list of strings is interpreted as list of indexes even though it contains strings

# The Boolean filtering as a key
ob2[ob2>0]  # the positions corresponding to the True values in the series would be returned
# Math operation on the Pandas series correspond to the vectorized operations in NumPy 
ob2*2
# Taking the exponential of the x values in the series 
np.exp(ob2)   # Operations analogous to operations in NumPy

# One could think of pandas series as an ordered dictionary:: mapping index to pd.series value
# Can be used in the contexts where dictionaries are used
np.rint(ob2) # rounding the values in the pandas series

# One can prove if certain key is present in pandas series 
"a" in ob2 # True
"f" in ob2 # False 
# Dictionaries can be used to create a Python dictionary 
stadata={"Ohio": 35000, "Texas": 71000, "Oregon": 16000, "Utah": 5000}
# pandas series from a dictionary 
stdt=pd.Series(stadata)
# Series can be converted back to a dictionary using to_dict() method 
stdt.to_dict()  #obtaining back our dictionary 

# Default the pd.Series accepts the key values of a dictionary 
# Further the order of the index method; the Pandas series can be specified using index method
st=['California','Ohio','Texas','Oregon']
ob4=pd.Series(stadata,index=st) 
ob4  # as California is not in the dataframe the NaN value is returned 

# The isna() or notna() pandas function should be used to detect the missing values
pd.isna(ob4) # True,False,False,False
pd.notna(ob4) # False,True,True,True

# Series also have it as instance method
ob4.isna() # True,False,False,False
# Series align by index in the arithmetic operations
stdt+ob4  # The values with corresponding indices were added 

# Both pd.Series as well as its index have the name attribute
ob4.name="States and Income"
ob4.index.name="States"  

# pandas series index can be altered by in place assignment 
ob2.index=['j','h','k','l']

# Pandas dataframes
data = {"state": ["Ohio", "Ohio", "Ohio", "Nevada", "Nevada", "Nevada"],
"year": [2000, 2001, 2002, 2001, 2002, 2003],
"pop": [1.5, 1.7, 3.6, 2.4, 2.9, 3.2]}   
# Creating a Pandas dataframe
frame=pd.DataFrame(data)

# The head method can be used to select the first five rows
frame.head()
# The tail method similarly returns last five rows
frame.tail()

# If we specify a column sequence the df columns will be organized in tha order
ndf=pd.DataFrame(data,columns=['state','pop','year'])
# If passing a column name not present in the dictionary then this column will be filled with NA values
ndf1=pd.DataFrame(data,columns=['state','pop','debt','year']) # NA values in the debt column 
# The columns parameters can be used to retrieve the columns 
ndf1.columns  # columns in the dataframe

# A column from the Pandas dataframe can retrieved using dictionary or dot notation 
ndf1['state'] # dict-like notation 
ndf1.year  # attribute style dot notation 
# Tab completion is generally a better method
#The returned pd.Series has the same index as the dataframe and their name is set accordingly 

# Rows can be retrieved using the .loc=>by name and .iloc=>by position attributes 
ndf1.loc[1] # returning the second row of the dataframe
ndf1.iloc[2] # obtaining the third row from the dataframe

# Each column in the dataframe can be assigned to a scalar value or an array of values
ndf1['debt']=15.6 # in each column
ndf1['income']=np.arange(100,700,100) # assigning a numpy array as a column 

# For list or np.array assignment the number of elements should match the length of data frame
# Series assigned to a dataframe will index aligned so that each indices not present in the Series will get NA values 
val=pd.Series([23,46,15],index=[2,3,4]) 
ndf1['age']=val
ndf1.age # only the values with corresponding index were assigned others contained NA 
# assignment to the column which doesn't exist will create a new column 

# Adding a new Boolean column if the state name is Ohio
ndf1['Ohio']=ndf1['state']=='Ohio'  # True if value is Ohio 
# The del keyword can be useed to delete columns from the data frame
del ndf1['Ohio']

# If nested dictionary is passed to pd.DataFrame:: the outer keys will be interpreted as colnames the inner keys will be interpreted as rownames
populations={'Ohio':{2000:1.5,2001:1.6},'Nevada':{2000:1.7,2001:1.8}}
df_pop=pd.DataFrame(populations)
df_pop  # the resulting dataframe with outer dictionary keys as column names and inner dictionary keys as row names

# The dataframe can be transposed in the similar way as a NumPy array 
df_pop.T  # rows and columns are being transposed
# if columns contain different data types they may be lost during transposingand retransposing the data 

# Alternatively we could specify index of a dataframe specifically 
df_pop2=pd.DataFrame(populations,index=[1,2])
df_pop2  # the indices of the dataframe 

# Dictionaries of pr.Series can be treated in the same way 
pdata={"Ohio":df_pop['Ohio'][:1],"Nevada":df_pop['Nevada'][:0]} 
new_popul=pd.DataFrame(pdata)  # The outer keys become row indices; the row names of the pd.Series are overtaken 

# Dataframes have both rows and columns attributes
ndf1.columns # the column names
ndf1.index # the indices of pd.Dataframe
# The column and index names can be assigned to a dataframe
# Unlike Sries dataframes have no .name attribute 
ndf1.columns.name="parameters"
ndf1.index.name="samples"

# Data frame's to_numpy() converts original dataframe to NumPy array 
n=ndf1.to_numpy() 
n[:2,1:]  # the first slice corresponds to rows; the second to columns

# index objects::pandas index objects are responsible for holding the axis labels
obj=pd.Series(np.arange(3),index=['a','b','c'])
index=obj.index 
index 
index[1:] # the series index is instance of index object 
# index objects are immutable and cannot be modified by the user
# creating an index object to path it further to the dataframe
labels=pd.Index(np.arange(3)) 
labels  # we have specific function to create a pd.Index object 
# Creating pd series specifying labels index parameter
ser=pd.Series([1.2,3.4,5.6],index=labels) 
ser.index is labels # True 
# pd.Index also behaves like a set of a fixed size
'state' in ndf1.columns # True
1 in ndf1.index # True 
# Yet unlike Python sets pd.Index can contain multiple identical values

# Reinexing in Pandas Dataframe 
obj=pd.Series([11,110,1100,22,220],index=['a','b','e','d','f'])  # the data and indices in the dataframe
# If we reindex the data the rows in the data would rearrenged accordingly 
obj.reindex(['a','b','c','d','e','f']) 
# if index is not present in the original data the resulting dataframe would obtain NA values

obj2=pd.Series(["purple","yellow","blue"],index=[0,2,4])  # creating a pandas series 
obj2.reindex(np.arange(6),method="ffill")  
# For a dataframe reindex can be used to change both the columns' and rows' indices
df_3=pd.DataFrame(np.arange(9).reshape(3,3),index=['a','b','c'],columns=['Munich','Hamburg','Dusseldorf'])
# Reindexing the rows
df_3.reindex(index=['a','d','b','c']) # New d row with NaN values
# Reindexing thecolumns
df_3.reindex(columns=['Hamburg','Dusseldorf','Munich','Mainz'])  # NaN values for the colname which did not exist 
# An alternative way is to use specify rows or columns in the axis parameter
cities='Paris','Munich','Dusseldorf'
df_3.reindex(cities,axis="columns")
# If all indices are already present in the dataframe: we can use .loc method o reindex the DataFrame
df_3.loc[["a","b","c"],["Dusseldorf","Hamburg","Munich"]] 

# Drop method canbe used to remove the rows or columns from the dataframe(df)
o2=pd.Series(np.arange(16),index=np.arange(20,36)) 
o2 # pandas series with corresponding index and value 
# drop method returns new object with indicated values deleted
o2.drop(24,inplace=True) # dropping thevalue in place so the original series get modified
o2.drop([33,34])  # lists can be also used as input for drop method

# in case of a dataframe index values can be deleted from either axis
data = pd.DataFrame(np.arange(16).reshape((4, 4)), index=["Ohio", "Colorado", "Utah", "New York"],columns=["one", "two", "three", "four"])
# Drop method can be applied on both index and columns' indices
data.drop(columns=["one","three"]) # used on columns
data.drop(index=["Utah"]) # used on the index
# Using rows and columns keywords in drop can specify the values to drop
# An alternative would passing axis=0 for rows and axis=1 for columns
data.drop("Ohio",axis=0)  
data.drop("two",axis=1)

# Indexing, Selecting and Filtering data
# Indexing of pandas Series works in the similar way as NumPy indexing except the index values can be used istead of the only integers in NumPy arrays
ser2=pd.Series(np.arange(4),index=['a','b','c','d'])
# Selecting the row corresponding to index 'a'
ser2['a'] 
ser2[1]  # the second row
ser2[1:3] # selecting first two rows
ser2[['b','d']] # using lists for value selection
ser2[[0,3]]  # using list of positions for value selection 
# Boolean indexing 
ser2[ser2>1]  

# Loc method should be prefered to select values by name 
ser2.loc[['a','d']]  # selecting the values corresponding to the indices
# Bracket indexing would treat integers in the index as labels if the series index contains them 
s_x=pd.Series(np.arange(4),index=[2,0,1,3])
s_x[[0,1,2]]  # selecting index value not on position 
s_y=pd.Series(np.arange(3),index=["a","b","c"])
s_y  # selecting using number's list in brackets in this case would return values based on their position
s_y[[1,0,1]] 
# There are two ways of indexing: iloc=> works with indexes; loc=> works with labels
ser_2=pd.Series(np.arange(21),index=[chr(i) for i in range(97,118)])
# Indexing using iloc and numeric position 
ser_2.iloc[[1,20,4]] 
# Indexing using loc and index names
ser_2.loc[['a','e','h']]
# Slicing with labels using loc works differently from normal list slicing in Python as both elements are sliced inclusively 
ser_2.loc["c":"j"] # both elements taken inclusively 
# Values can be assigned to the slices, thus altering the original dataframe
ser_2.loc["d":"h"]=2
# Both loc and iloc are always used with the squared brackets
d= pd.DataFrame(np.arange(16).reshape((4, 4)),index=["Ohio", "Colorado", "Utah", "New York"],columns=["one", "two", "three", "four"])
# Retrieving the dataframe data using column indexing
d["one"]  # selecting a column from a dataframe
d[["two","four"]] # selecting multipe columns as a list 
# Selection using Boolean dataframes
d[d["four"]>3]  # The Boolean mask consists of True/False values 
# The rows can be sliced using the row slicing
d[:3] 
# The Boolean indexing can be used to assign certain scalar value to the True values
d[d["three"]>6]=8
# Selecting rows and columns by integer->iloc and by label->loc works for the dataframes as well
# Selecting a single row by label using loc
d.loc["Utah"] # the result is Series containing column labels as index
# To select multiple rows use sequence of labels
d.loc[["Utah","New York"]]  
# loc selection allows combining both rows and columns separated by comma
d.loc["Colorado",["three","four"]] # the first position are rows; the second position are columns
# Similar row selection can be performed using iloc and an index of a row
d.iloc[2]
d.iloc[[2,0]] # selecting multiple rows using lists 
d.iloc[2,[3,0,1]] # selecting the third row and columns from the list
d.iloc[[1,2],[0,2,3]] # selecting multiple rows and columns from the dataframe 
#Both functions work with slices in addition to labels and lists
d.loc[:"Utah",["three","four"]] # selecting rows until "Utah", and columns:"three","four"
d.iloc[:,1:] # selecting all rows and columns from the second

# Boolean arrays can be used with both loc and iloc
d.loc[d["four"]>5]  

# Chained assingment in Pandas
# Using .loc and .iloc indexing we could assign different values to Pandas dataframe
d.iloc[3]=np.array(range(4))
d.iloc[2]=np.arange(4) # assignig rows to arrays using index based indexing
d.loc[d["three"]>2]=8
d  # assigning the whole to value 8
#Chained indexing in Pandas is in generally to be avoided 

# Arithmetic and data alignment 
# When adding two objects if indices are not the same the resulting index will be the union of indices
s1=pd.Series([1.2,3.6,-7.8,9.1,2.3], index=['a','c','d','e','f'])
s2=pd.Series([2.3,-4.2,9.1,3.4,-5.6,7.8,9.0],index=['a','b','c','f','d','h','j'])
s2 # pandas series 
# Taking the sum of two pandas series
s1+s2  # Indices that don't overlap are assigned to NA values; which would not be further propagated

# Aligning two dataframes with each other: alignment is performed on both rows and columns
df1=pd.DataFrame(np.arange(9).reshape(3,3), index=["Oregon","Colorado","New Mexico"],columns=list('abc'))
df2=pd.DataFrame(np.arange(12).reshape(4,3), index=["Oregon","Colorado","New Mexico","Texas"],columns=list('abc'))
df1+df2  # the NA values are assigned to the Texas column 
# Adding two dataframes returns a dataframe with both and columns being a union of the original rows and columns
# Yet only the values in the intersection are being filled

#If two dataframes that contain 0 rows and columns in common are added the result will contain all NAs
d1=pd.DataFrame({"A":[1,2]})
d2=pd.DataFrame({"B":[-2,3]})
d1+d2  # the sum of two dataframes will yield a dataframe with all NA values 

# Arithmetic operations with fill values
df1=pd.DataFrame(np.arange(16).reshape(4,4),columns=list('bcde'))
df2=pd.DataFrame(np.arange(12).reshape(4,3), columns=list("bca"))
df2
df1 
# Asssigning NA to a certain value
df1.loc[1,'b']=np.nan
# Adding these dataframes results in missing values in the positions that don't overlap 
df1+df2 
# An alternative of summing by + sing is the add method
df2.add(df1,fill_value=0.0)   # As the sum method is used the values from the unique positions are taken over in the resulting dataframe
# fill_value argument using to fill missing positions by the given value

# Each arithmetic method on the dataframes has a reverse counterpart: for example division 
1/df1  # the reverse values in the dataframe
df1.rdiv(1) # this two operations are analogous
# Reindexing series or a dataframe
d1=pd.DataFrame(np.arange(12).reshape(3,4),columns=["a","b","c","d"])
d2=pd.DataFrame(np.arange(15).reshape(3,5),columns=list('abcdm'))
d1.reindex(columns=d2.columns,fill_value=0)  # specifying the fill_value assigned to NA values of the dataframe

# Operations between dataframes and Series
arr=np.arange(12).reshape(3,4)   # NumPy array with 3 rows and 4 columns
n=arr[0]  # the first row of the NumPy array 
arr-n
# The substraction is performed once per each raw whereby the result is further broadcasted along the entire raw
#Operations between Data Frames and Series are similar
d_f=pd.DataFrame(np.arange(12).reshape(3,4),columns=["Oregon","Texas","Ayowa","New York"],index=list("bcd"))
d_f.iloc[0] # the first raw of the data frame 
# By default while we substract Series from the Dataframe the index of series is matched along the columns of the data frame broadcasting the results along the rows
d_f-d_f.iloc[0]
d_f-d_f.iloc[1] # broadcasting the values along the columns
# If a valus is not found in either series index or dataframe columns; the values will be reindexed to form a union 
d1=pd.Series(np.arange(3),index=list("abs"))
df_=pd.DataFrame(np.arange(12).reshape(4,3), columns=list("abf"))
d1+df_ # only the union of column indices are taken for the operation 
# For broadcasting over columns the arithmetic method must be used and the axis has to be specified
df_ 
ser3=df_['a']
ser3
# Broadcasting over the columns
df_.sub(ser3,axis="index") # axis you pass is the axis to match on 

# Numpy's elementwise functions also work on Pandas objects
frame=pd.DataFrame(np.random.standard_normal(16).reshape(4,4),columns=list("abcd"),index=['Utah','Ohio','Texas','Oregon'])
# Applying Numpy ufunc
np.abs(frame) 
# DataFrame's apply method enables applying a function to a column or a row
def f1(x):
    return x.max()-x.min()
frame.apply(f1,axis='index')  # applying a function across index 
frame.apply(f1,axis='columns') # applying a function across columns 
# Yet, many common functions like sum() and mean() 
frame.max(axis="index")
frame.sum(axis="columns")
# The result must not be scalar it can be as well an array or Series
def f2(x):
    return pd.Series([x.min(),x.max()], index=['min','max'])
frame.apply(f2, axis="index")
# For elemnentwise function applying on the dataframe 
def my_format(x):
    return f"{x:.2f}"
frame.applymap(my_format)  # each cell now contains element with 2 floating points
# Series have a map function to apply an elementwise method
def pot(x):
    return x**8
frame["a"].map(pot)  # applying a function on a pandas Series

# Sorting and Ranking the DataFrame 
# sort_index() method enables sorting by index or label
obj=pd.Series(np.arange(4),index=['d','b','a','c'])
obj.sort_index()  # lexographic sorting based on the series index
# Index sorting in the dataframes can be done both along index or columns
frame=pd.DataFrame(np.arange(8).reshape(2,4),index=["three","one"],columns=['d','a','b','c'])
frame.sort_index(axis='index') # sorting by index 
frame.sort_index(axis="columns") # sorting by column names
# By default data is sorted by ascending order but it can be sorted by descending order too
obj.sort_index(ascending=False) # sortng values in the descendinging order
frame.sort_index(axis="columns",ascending=False) # sorting values in the descending order

# sort_values method can be implemented to the axis by its values 
s=pd.Series([17,3,8,4,6,7],index=list('abcdef'))
s.sort_values() # sorting values in the ascending order
# Any missing values are sorted to the end of the pd.Series by default 
s1=pd.Series([np.nan,20,7,np.nan,-3])
s1.sort_values() # NA are put at the end of the sorted series
# the na_position parameter can be used to change this default setting 
s1.sort_values(na_position="first") # Leaving the NA values at the beginning of Pandas series
# In case of the Data Frame sorting can be done on multiple columns
d_f=pd.DataFrame({'a':[-7,8,18,3],'b':[9,11,20,25]})
d_f.sort_values(["b","a"]) # sorting multiple columns if their trend is corresponding 

# Ranking can be used to assign certai values to pd.Series or pd.DataFrames 
obj = pd.Series([7, -5, 7, 4, 2, 0, 4])
obj.rank() # returning index and a corresponding rank based on the ranking 
# Ranking can be done in the descending order too
obj.rank(ascending=False) # ranking based on average i the descending order
#ranking in dataframes can be done along both rows and columns\
df1=pd.DataFrame({'a':[1,13,-8],'b':[9,17,-1],'c':[3,4,2]})
df1.rank(axis='columns') #ranking along index across columns
df1.rank(axis="index") # ranking along column across index

# Axis labels with duplicate values 
obj=pd.Series(np.arange(5),index=['a','b','b','c','d'])
# is_unique property of the index can say if the data in the index is unique
obj.index.is_unique # False
# The main difference is slicing the data from series with doubled indeces
obj["a"] # returns a scalar value
obj['b'] #returns Series for a douplet 
# The same logic extends on the dataframes
df=pd.DataFrame(np.random.standard_normal(15).reshape(5,3),index=["a", "a", "b", "b", "c"])
df.loc["a"] # 2 rows are selected
df.loc["c"]  # pd.Series returned

# Summarizing and statistical methods on pandas DatafFrames
# Returns a scalar value from pd.Series; and pd.Series for pd.Dataframe
df=pd.DataFrame([[1.4,np.nan],[7.1,-4.5],[np.nan,np.nan],[0.75,-0.13]],columns=["one","two"],index=["a","b","c","d"])
# The sum() function retuens pd.Series containing column sums
df.sum(axis="columns") # the sum along the index
df.sum(axis='index') # the sum along the columns 
# If all values in a row or in the column are NA the result is NA
# If any of the values is not NA it determines the output
# skipna=False returns NA in any row or column containing NA
df.sum(axis="index",skipna=False)
df.sum(axis="columns", skipna=False)
# some operations like mean() require at least non-NA value to yield a result 
df.mean(axis='columns') 
# some methods return the indices very the values are attained
df.idxmax(axis="index")
# Other methods are accumulations
df.cumsum(axis="index") # returning a cumulative sum along the columns
# describe method produces multiple statistics in one shot 
df.describe()
# on non-numeric data describe() provides different statistics
df_1=pd.Series(['a','a','b','c']*4)
df_1.describe()

# Covariance and correlation using Pandas
price=pd.read_pickle("yahoo_price.pkl")
volume=pd.read_pickle("yahoo_volume.pkl")
price.head(5)
volume.head(5) 
# Looking the percentage changes in the companies prices
returns=price.pct_change()
# cov and corr methods compute covariance and correlation between two series aligned aligned by index
returns['AAPL'].corr(returns['IBM'])
returns['MSFT'].cov(returns['GOOG'])
# corr() and cov() methods on the other hand return a full correlation or covariance matrix respectively 
price.cov()
price.corr()
# corrwith() method allows computing correlation between dataframe's columns or rows and the other dataframe or series
returns.corrwith(returns['IBM']) 
# if passing a data frame correlation would be calculated on matching column names
returns.corrwith(volume)
# alternatively we could pass axis='columns' and conduct operation along the rows
# the data is aligned by label before correlation is computed

obj = pd.Series(["c", "a", "d", "a", "a", "b", "b", "c", "c"])
# unique function returns the unique instances in the DataFrame
obj.unique()  # the data is not returned in the sorted order
# value_counts() computes Series containing value frequencies
val_c=obj.value_counts()
val_c # returned is a count type: the resulting series is sorted in descending order
# isin() method performs a vectorized membership check 
mask=obj.isin(['a','b'])  # returned is a Boolean array with True/False values
# isin() can be useful to filter data to a subset of data
obj[mask]
# get_indexer() method on pd.Index returns 
to_match = pd.Series(["c", "a", "b", "b", "c", "a"])
uni_vals=to_match.unique() # an array of unique values
indices=pd.Index(uni_vals).get_indexer(to_match) # obtaining the indices corresponding to the unique values 
indices

data = pd.DataFrame({"Qu1": [1, 3, 4, 3, 4], "Qu2": [2, 3, 1, 2, 3],"Qu3": [1, 5, 2, 4, 4]})
data
data['Qu1'].value_counts().sort_index() # sorting the values 
# In order to calculate value in each column the apply() method can be used
data.apply(pd.value_counts).fillna(0)
# value_counts() method on DataFrames: determines the occurences of each distinct row in the data frame
data=pd.DataFrame({"a":[1,1,1,2,2],"b":[0,0,1,0,0]})
data.value_counts()  # counts of each row type

