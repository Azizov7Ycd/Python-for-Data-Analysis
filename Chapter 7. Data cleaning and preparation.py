# Importing necessary libraries
import pandas as pd
import numpy as np
import random
from pathlib import Path
import re  
# Handling missing data
float_data=pd.Series([12,-3,np.nan,4])
# .isna method returns True where the NA data 
float_data.isna()
# both built-in Python None as well as np.nan are treated as mising data 
string_data = pd.Series(["aardvark", np.nan, None, "avocado"])
string_data.isna() # False,True,True,False 
# the other Series
float_data = pd.Series([1, 2, None], dtype='float64')
float_data # NaN at None position 
# proving using isna method 
float_data.isna()
# dropna() method on pandas Series returns indices and non-NA values 
data = pd.Series([1, np.nan, 3.5, np.nan, 7])
data.dropna() # dropping NA values 
# it is the same as doing 
data[data.notna()] 
# notna returns True if the value is not NA and False otherwise
data = pd.DataFrame([[1., 6.5, 3.], [1., np.nan, np.nan],[np.nan, np.nan, np.nan], [np.nan, 6.5, 3.]])
# by default dropna() drops any rows containing the missing values 
data.dropna()
# passing how='all' will drop rows where all elements are NA
data.dropna(how='all')
# IMPORTANT these functions return a new object by default and don't modify the original object 
data.loc[:,4]=np.nan  # assigning the 4th column to NA
# specifying the axis parameter we can drop the NA values from columns
data.dropna(axis="columns",how='all') # dropping a column conatining all NA values
data.dropna(axis='index',how='all')  #specifying index we can drop values from rows
# tresh argument to indicate rows containing at most certain number of NA values
data=pd.DataFrame(np.random.standard_normal(21).reshape(7,3))
data.iloc[:4,1]=np.nan
data.iloc[:2,2]=np.nan # assigning several NA values
data.dropna() # dropping rows with any NA values
data.dropna(axis="index",thresh=2)
# dropping everythin with 2 NAs and more
# fillna method can be used to fill the holes by certain values
# if passing a constant all NAs are filled by it 
data.fillna(0)
# filling all NAs by 0
# calling fillna with a dictionary one can use different fillvalue for each column 
data.fillna({1:0.5,2:3})
# interpolation methods 'ffill' forward fill and 'bfill' backward fill can be used with fillna as well 
df=pd.DataFrame(np.random.standard_normal((6,3)))
df.iloc[3:,2]=np.nan # Assigning NA values 
df.fillna(method='ffill')  # fowardfill method=> for filing data in a dataframe
# limit parameter can be used to control the number of NA values that are filled
df.fillna(method='ffill',limit=2)
# One could also impute the mean or median statistics using fillna
df.fillna(df.mean(axis="index"))
# Data transformation 
# Removing duplicate values from a dataframe
data=pd.DataFrame({'k1':['one','two']*3+['two'],'k2':list(random.choices([1,2],k=7))})
data  # the dataframe 
# duplicated() method can be used to find the duplicate rows from a dataframe
data.duplicated() # output is a Boolean array
# relatedly, the drop_duplicate method returns a dataframe with the duplicate rows dropped out
data.drop_duplicates()  
# alternatevily one could specify a subset of columns to detect duplicates
data["v1"]=range(7) # creating a new column 
# specifying a subset; specific column the diplicate dropping is made from 
data.drop_duplicates(subset="k1") 
# by default drop_duplicates keeps the first instance in a dataframe 
# by specifying keep="last" we an specify keeping last instances in the rows
data.drop_duplicates(subset=["k1","k2"],keep="last") # keeping the last instances of the duplicates

# Creating an example dataframe 
data = pd.DataFrame({"food": ["bacon", "pulled pork", "bacon", "pastrami", "corned beef", "bacon","pastrami", "honey ham", "nova lox"],"ounces": [4, 3, 12, 6, 7.5, 8, 3, 5, 6]})
data
# a dictionary to be mapped as an additional column
meat_to_animal = {
"bacon": "pig",
"pulled pork": "pig",
"pastrami": "cow",
"corned beef": "cow",
"honey ham": "pig",
"nova lox": "salmon"
}
# the map method applied on Series accepts a dictionary-like object containing the mapping to do 
data["animal"]=data["food"].map(meat_to_animal)
data # a dataframe with a new column 
# we could also pass a function that does all the work 
def get_animal(x):
    return meat_to_animal[x]  # creating a function that does all the work 
data["food"].map(get_animal)
# Replacing values 
data = pd.Series([1., -999., 2., -999., -1000., 3.])
# We can use replace method for ex. to replace -999 with NA
data.replace(-999.,np.nan)
# One could also pass a list containing multiple data to replace
data.replace([-999,-1000],np.nan) 
# To use different replacement for each value one could pass a list of substitutes
data.replace([-999,-1000],[np.nan,0]) 
# the first list are the values to substitute; the second list are the values to place instead of them 
# the argument passed can also be a dictionary 
data.replace({-999:np.nan,-1000:0}) # passing a dictionary to replace is possible as well 

# Renaming axis indices
df=pd.DataFrame(np.arange(12).reshape(3,4),columns=["one","two","three","four"],index=["Ohio", "Colorado", "New York"])
# Like Series axis indices have a map method 
def transform(x):
    return x[:4].upper() # taking 4 first letters and applying uppper method 
# mapping the function to dataframe's index
df.index.map(transform)
# it is possible to assign the mapped index to the dataframe's index attribute 
df.index=df.index.map(transform)
df  # the resulting dataframe 
# rename method allows modifying the dataframe's index and column values in place
df.rename(index=str.title,columns=str.upper)
# rename method also accepts a dictionary to rename the values 
df.rename(index={"OHIO":"INDIANA"},columns={"three":"peekabo"})

# Discretization and Binning 
# The continous Pandas data is often separated into groups=> bins for further working with the data
ages = [20, 22, 25, 27, 21, 23, 37, 31, 61, 45, 41, 32]
# the bins ages groups are going to be grouped into
bins = [18, 25, 35, 60, 100]
# to sort the ages in bins pd.cut method can be used
age_categories=pd.cut(ages,bins)
type(age_categories) # a special categorical object is returned by this function 
# each bin is identified by lower and upper values identifying boarders of each been 
# looking at the bins' positions
age_categories.codes # returns to which category each element belongs to 
age_categories.categories # returns data categories present in the data
# looking at the first categories from the categories
age_categories[0]
# counting the number of elements in each in category 
pd.value_counts(age_categories)
# it is possible to change the inclusivness and exclusiviness of categories using right=False
age_cat=pd.cut(ages,bins,right=False)
age_cat  # the right boarder becomes not inclusive in this case
# labels option can be passed to pd.cut to rewrite the default bin labeling
group_names = ["Youth", "YoungAdult", "MiddleAged", "Senior"]
age_cat=pd.cut(ages,bins,labels=group_names)
pd.value_counts(age_cat) # counting the number of values per bin 
# if passing the number of bins into pandas instead of the explicit bin edges; Pandas will compute equal-length bins based on the maximum and minimum values 
df=pd.Series(np.random.uniform(1,20,size=12))
bins=pd.cut(df,4,precision=2) # precision parameter indicates the number of digits after the comma
pd.value_counts(bins) # counting the values number per bin 

# pandas qcut function bins the data based on sample quantiles
# thus the bins would contain roughly the same number of objects in each bin 
data=np.random.standard_normal(1000)
quartiles=pd.qcut(data,4,precision=2) # making 4 bins whereby each bin corresponds to a quartile
quartiles  # showing the resulting quartiles 
pd.value_counts(quartiles) # gettting 250 numbers in each quartile
# it is also possible to specify custom quantiles like:
pd.qcut(data,[0,0.1,0.5,0.9,1]).value_counts() # there are two 40% and two 10% quantiles

# Detecting and filtering outliers 
data=pd.DataFrame(np.random.standard_normal((1000,4)))
# describing the resulting data
data.describe() # returning general statistics about the data
# looking at data in the second column which exceeds 3 in absolute value 
col=data[1]
col[col.abs()>3]  # 2 values found
# Applying any method on Boolean DataFrame allows retrieving the data corresponding to the filter
data[(data.abs()>3).any(axis='columns')]
# The code to cap the values outside this interval to either -3 or 3
# np.sign() returns a sign of a value
data[(data.abs()>3)]=np.sign(data)*3  
# describing data drom out dataframe
data.describe() 
# np.sign() produces -1, 0 or 1 based on the fact if values in the df are positive or negative
np.sign(data) # returning the signs

# Permutation and Random Sampling in a dataframe
df=pd.DataFrame(np.arange(35).reshape(5,7),columns=[f"a{i}" for i in range(1,8)] ,index=[str(x) for x in range(5)]) 
# using np.random.permutation produces an array of indices indicating a new ordering
sampler=np.random.permutation(5)
# the created array can be further used in .iloc based indexing
df.iloc[sampler]  # rows are rearranged in the specified positions 
# arranging columns in random order
col_sampler=np.random.permutation(7)
df.iloc[:,col_sampler]  # shuffling column indices in the random order
# To select a random subset of rows the sample method can be applied whereby each row or column would appear only once 
df.sample(n=3,axis="index")  # taking a random subset of rows 
df.sample(n=4,axis="columns") # taking a random subset of columns
# if we specify replace=True we would get a a Series or Dataframe with repeating values
ser=pd.Series([5,7,-1,6,4])
ser.sample(n=10,replace=True) #  obtaining 10 values including duplicates
# each categorical column can be represented by 1s and 0s in a way called dummy represntation 
df = pd.DataFrame({"key": ["b", "b", "a", "c", "a", "b"],"data1": range(6)})
# pandas.get_dummies function can be used to get dummies representation of specified columns
pd.get_dummies(df["key"])  # returns a dataframe containing True in the position of the value and False if the value is absent
# the prefix parameter in get_dummies method can be added to the column name of the dataframe
dummies=pd.get_dummies(df["key"],prefix="key")
# joining the original dataframe with the dummy values
df_with_dummy=df[["data1"]].join(dummies) 

# in order to get dummy representation of rows containing multiple different values the other approach should be chosen
data_path=Path(r"C:\Users\User\Downloads\movies.dat")
mnames = ["movie_id", "title", "genres"]
movies=pd.read_table(data_path,sep="::",header=None,names=mnames,engine="python")
# looking at the first 10 rows
movies[:10]
# in case of multiple group emembership encoded in the delimiter string str.get_dummies was introduced
dummies=movies["genres"].str.get_dummies("|")
dummies.iloc[:10,:]  # the first 10 rows
# Then the dummies DataFrame can be combined with the orifinal dataframe also adding the "Genre_" prefix
movies_windic=movies.join(dummies)
# It is often useful to combine get_dummies and cut methods for making
np.random.seed(1000)
values=np.random.uniform(size=10)
bins=[0,0.2,0.4,0.6,0.8,1]
pd.get_dummies(pd.cut(values,bins))  # representation to which range does each value belong to 
 
# Extention data types
s=pd.Series([1,2,3,None])

# Manipulating strings in Pandas DataFrames
val="a,b ,guido"
val.split(",")  # split method returns a list from a string
# split is often combined with strip to trim the whitespaces
l=[v.strip() for v in val.split(",")]
l # a list with stripped elements without the trailing whitespaces
# the strings can be concatenated using addition 
first,second,third=l
r=first+"::"+second+"::"+third # string containing the separated values 
# a more Pythonic way is to join a list using .join method
out=r.join("::") # returns a string joined by a specified separator 
# the in keyword can be used to test if a substring is within a string
"guido" in val # True the value is in the string
# index built-in method returns the substring's location in the source string
val.index(",")  # the substring at the second position 
# if substring is not present in the source string an error is returned
val.index("#")
# relatedly, count returns the number of occurences of a particular substring 
val.count(",")  # 2 returned
# replace method can be used to substitute one pattern to another; it is also commonly used to delete patterns while passing an empty string
n_v=val.replace(",",":")
n_v2=val.replace(",","")  # creating an empty space instead of comma

# re module functions fall into three groups: substitution, matching and splitting
# example: splitting a string with a variable number of space characters
text = "foo bar\t baz \tqux"  # a string with whitespaces and tab characters
# splitting the string using whitespace characters \s+ regex describing one or more space characters 
re.split(r"\s+", text)  
# when using a split function the regex expression is firstly compiled and then the function is conducted
# alternatively one could compile the regex expression by his or her own 
regex=re.compile(r"\s+")
regex.split(text)  # splitting the text based on regex
# findall method can be used to find all elements matching the regex expression 
regex.findall(text)  # all whitespace characters returned 

# matching the email adresses
text = """Dave dave@google.com
Steve steve@gmail.com
Rob rob@gmail.com
Ryan ryan@yahoo.com""" # A string containing all email adresses
pattern = r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,4}" # creating a regex pattern 
# compile a pattern expression into a Pattern object 
regex=re.compile(pattern, flags=re.IGNORECASE)  # making regex expression case insensitive
# using findall produces a list of matched objects
regex.findall(text) 
# search returns the first instance that matches to a pattern object 
m=regex.search(text)
m # returned is a match object 
text[m.start():m.end()]  # returnedis the start and end position in the string 
# regex.match will match only if patten is at the start of the string
print(regex.match(text))  # None is returned as the pattern not at the string's beginning 
# regex.sub will replace a pattern by the specified value
print(regex.sub("REDACTED",text))   
# if wanting to retrieve the name, user_name and domain_name these parts should be separated by parentheses
pattern = r"([A-Z0-9._%+-]+)@([A-Z0-9.-]+)\.([A-Z]{2,4})" # the regex expression to match 
regex=re.compile(pattern,flags=re.IGNORECASE) # creating a Pattern object 
# The match object returns a tuple of components within its group method
m=regex.match("wesm@bright.net")
m.groups() # returning a tuple as the result 
# findall returns returns a list of tuples if the pattern has groups 
regex.findall(text)
# the re.sub function also has \1;\2 and so forth methods to retrieve the objects from 
print(regex.sub(r"Name: \1, Domain: \2, Suffix: \3", text))

# String functions in Pandas
data = {"Dave": "dave@google.com", "Steve": "steve@gmail.com","Rob": "rob@gmail.com", "Wes": np.nan}
# Creating pd.Series from a dictionary 
ser=pd.Series(data)
# looking for the missing values 
ser.isna() 
# while we could use lambda functions to map Series elementsthis approach might not be always efficient
ser[:3].map(lambda x:x[:4].title())
# Series' str. attribute can be used for string manipulation methods
gm=ser.str.contains("gmail@com")
type(gm)  # Series object is returned 
# casting data to Pandas string dtype
ser.astype('string')   
ser.str.contains("gmail")  # proving if Series contains certain part 
# Regular expressions can be used with str. attribute too along with the Regex expressions 
pattern = r"([A-Z0-9._%+-]+)@([A-Z0-9.-]+)\.([A-Z]{2,4})"
ser.str.findall(pattern,flags=re.IGNORECASE)
# Using get method the vectorized retrieval of elements can be achieved 
mat=ser.str.findall(pattern,flags=re.IGNORECASE).get(1)
mat  # the second string in the tuple is returned 
# The string can be sliced using [:] method
ser.str[:4] # first 4 elements of the string are returned
# str.extract returns the regex groups as a DataFrame
df=ser.str.extract(pattern,flags=re.IGNORECASE)
df.iloc[:2,:]  
# unique() method returns the unique elements from a Series 
# value_counts() retrieves the frequency of certain elements in the Series
values = pd.Series(['apple', 'orange', 'apple','apple'] * 2)
list(values.unique())  # a list of unique values
values.value_counts().sort_values(ascending=False)
# Dimension tables are widely used to store data by assigning 
# The data is stored as integer keys referencing to dimensionality table 
values=pd.Series([0,1,0,0]*2)
dim=pd.Series(['apple','melon'])
# take method can be used to restore the original series
dim.take(values)
# The integer represntation is called categorical or dictionary-encoded representation 
# The array of distinct values: dictionary,levels or categories
# The integers refering each to a distinct value: category codes 
fruits = ['apple', 'orange', 'apple', 'apple'] * 2
# list's length 
N=len(fruits)  
# Creating a random number generator
rng=np.random.default_rng(seed=1000) 
# Creating a dataframe
df=pd.DataFrame({'fruits':fruits,'basket_id':np.arange(N),'count':rng.integers(3,15,size=N),'weights':rng.uniform(0,4,size=N)})
# range built-in function is an has the NumPy alernative np.arange 
df.reindex(['basket_id','fruits','count','weights'],axis="columns")
# the category of fruits can be changed using astype(category) method
cat=df['fruits'].astype('category')
# The fruits Pandas Series are now instance of pandas.Categorical 
# Categories type can be accessed using .array attribute
c=cat.array
# each Categorical object has categories and codes attributes
c.categories
# Each category also has a codes attribute
c.codes
# To map codes to categories we could enumerate the categories attribute and convert to a dictionary 
dict(enumerate(c.categories)) 
# A column of a dataframe can be assigned to categorical type
df['fruits']=df['fruits'].astype('category')
df["fruits"]  # the resulting column is transferred to categorical type
# Pandas Categorical can also be created from the other sequence types
my_categories=pd.Categorical(['foo', 'bar', 'baz', 'foo', 'bar'])
my_categories
# from_codes construct can be used if the categorical data was obtained from the other source
categories = ['foo', 'bar', 'baz']
codes = [0, 1, 2, 0, 0, 1]  
my_data=pd.Categorical.from_codes(codes,categories)
# Unless specified Categorical conversions assumes no specific ordering of the Categories
# The ordering of the categories has to be specified; for that ordered=True must be specified
ordered_cat=pd.Categorical.from_codes(codes,categories,ordered=True)
# the method as_ordered can be used to convert an unordered categorical instance into an ordered one
my_data.as_ordered()
# Creating a random number generator
rng=np.random.default_rng(seed=1000)  # creating an instance of random number generator type
# generating 1000 standard normal points
draws=rng.standard_normal(size=1000)
draws[:5]
# Computing quartile bining of the data
quar=["Q1","Q2","Q3","Q4"]
quartiles=pd.qcut(draws,4,labels=quar) 
quartiles.codes # codes corresponding to the data
quartiles.categories # the categories of the quartile data 
# creating Series from binned data
bins=pd.Series(quartiles,name='quartile')
# grouping the draws data based on quartile
res=(pd.Series(draws).groupby(bins).agg(['count','min','max']).reset_index())
res['quartile'] # the original categorical ordering is kept 
# Categorical variables can significantly improve the memory usage
N=10_000_000
labels=pd.Series(['foo','bar','baz','fox']*(N//2))
# converting labels to categorical 
categories=labels.astype("category")
# now we could note that labels use significantly more memory than categories
labels.memory_usage(deep=True)
categories.memory_usage(deep=True)

# Creating categorical series
s = pd.Series(['a', 'b', 'c', 'd'] * 2)
c=s.astype("category")
# A special accessor .cat provides access to ctegorical methods
c.cat.codes  # returning the codes for the categories
c.cat.categories  # returning the respective categories
# set_categories method can be used if there more categories in the data yet not all of them are observed
actual_categories = ['a', 'b', 'c', 'd', 'e']
cat_s2=c.cat.set_categories(actual_categories)
# Applying value_counts() method on the categories
c.value_counts()
cat_s2.value_counts() # an additional e category is added to Pandas Series
# remove_unobserved_categories can be used to trim unused categories
cat_s3=cat_s2[cat_s2.isin(['a','b'])]
cat_s3.value_counts()  # returning several empty categories
cat_s3.cat.remove_unused_categories()
# One-hot encoding or dummy variables
cat_s = pd.Series(['a', 'b', 'c', 'd'] * 2, dtype='category')
pd.get_dummies(cat_s)