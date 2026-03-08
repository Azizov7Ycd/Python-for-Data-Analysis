# Importing necessary libraries
import pandas as pd
import numpy as np
from pathlib import Path
import json 
import seaborn as sns 
import matplotlib.pyplot as plt 
# US Gov dataset
p_j=Path(r"C:\Users\User\Downloads\example.txt")
# Printing the first lines of the file 
with open(p_j) as f:
    print(f.readline())  # Printing lines of the file
# Converting JSON into lists of Python dictionaries using JSON method 
with open(p_j) as f:
    data=[json.loads(line) for line in f]
# The first dictionary
data[0] 
# Counting the most common time zones using list comprehension 
time_zones=[rec["tz"] for rec in data if 'tz' in rec.keys()]
# Throwing away the missing data from the list 
time_zones=[zone for zone in time_zones if len(zone)>2]
# Counting time zones using Python standard library 
def get_counts(sequence):
    counts={}
    for x in sequence:
        if x in counts.keys():
            counts[x]+=1
        else:
            counts[x]=1
    return counts 
get_counts(time_zones)
# Counting using defaultdictionary
from collections import defaultdict
d=defaultdict(int)
def ge_counts(data):
    for x in data:
        d[x]+=1
    return d 
ge_counts(time_zones) 
# returned is a dictionary the number of users per zone can be retrieved specifying the key 
d['Europe/Amsterdam']
# Creating the lists of tuples from a dictionary and sorting it 
def common(counts,n=10):
    l=[(count,zone) for zone,count in counts.items()]
    l.sort(reverse=True)
    return print(l[:n])
common(d,5) 
# An alternative way would be to employ the Counter class from collections
from collections import Counter 
c=Counter(time_zones)
# most_comon method returns the most frequent time zone from the couter object 
c.most_common(10)
# Pandas DataFrame can be created from the list 
df=pd.DataFrame(data)
df.info()  # Retrieving information about the dataframe
df["tz"].head()  # The first time zones from the list 
# value_counts() method can be used for the Series to retrieve time zones in the descending order
new_d=df["tz"].value_counts()
new_d[:10] 
# Filling the missing values in the frame[time zone]
clean_tz=df['tz'].fillna("Missing")
clean_tz[clean_tz==""]="Unknown"
tz_counts=clean_tz.value_counts()
tz_counts.head() 
# Creating a Seaborn plot from the most common time zone in the data set 
subset=tz_counts.head()
sns.barplot(y=subset.index,x=subset.to_numpy(),palette="Set1")
# ["a"] contains the name of application or deviced used to perform URL shortening
df["a"][50][:32] # the 51th element 
# Creating Series with browser's name
results=pd.Series([x.split()[0] for x in df["a"].dropna()]) 
results.head(10) 
# Creating the value counts object looking at the most frequent browsers
count=results.value_counts()
count.head(8)
# Decomposing time zones into Windows and non-Windows users
cframe=df[df["a"].notna()].copy()
len(cframe)  # Length of the copied dataframe 
# Creating additional column showing whether the browser in Windows or not
cframe["os"]=np.where(cframe["a"].str.contains("Windows"),"Windows","Not Windows")
# Grouping the data by time zone and this new list of operating systems
grouped=cframe.groupby(['tz','os'])
agg_counts=grouped.size().unstack().fillna(0) 
agg_counts.head()  # head of the aggregated columns 
# Creating an index array from the counts of the row counts
indexer=agg_counts.sum(axis=1).argsort() # indices for sorting 
indexer.values[:10]  
# df take method returns dataframe rearrenged in the actual order of the rows
count_subset=agg_counts.take(indexer)[:-10:-1] 
# Pandas has convenience method nlargest for doing the same thing 
agg_counts.sum(axis=1).nlargest(20) 
# Creating a barplot of operating system per region
agg_counts=agg_counts.stack()
agg_counts.name="total"
agg_counts=agg_counts.reset_index()
agg_counts.head(10) # Looking at first 10 rows of the dataframe
# Creating the barplot with separation based on operating system 
show=agg_counts.sort_values('total',ascending=False)[:20]
sns.barplot(y="tz",x="total",hue="os",data=show) 
# Computing the normalized sum 
g=agg_counts.groupby("tz")
result2=g["total"]/g["total"].transform("sum") 

# MovieLens dataset 
p_users=Path(r"C:\Users\User\Downloads\users.dat")
p_ratings=Path(r"C:\Users\User\Downloads\ratings.dat")
p_movies=Path(r"C:\Users\User\Downloads\movies (1).dat")
# Reading these tables
unames = ["user_id", "gender", "age", "occupation", "zip"]
users=pd.read_table(p_users,sep="::",names=unames,header=None,engine="python")      
rnames = ["user_id", "movie_id", "rating", "timestamp"]             
ratings=pd.read_table(p_ratings,sep="::",names=rnames,header=None,engine="python")
mnames = ["movie_id", "title", "genres"]
movies=pd.read_table(p_movies,sep="::",header=None,names=mnames,engine="python") 
# Merging the columns of three dataframes 
# By default merge method finds the overlapping columns between the dataframes
m1=pd.merge(pd.merge(ratings,users),movies) 
# Getting the mean ratings per movie grouped by gender
m1.head(3)
mean_ratings=m1.pivot_table(values='rating',columns=["gender"],index="title")
mean_ratings.head(2) # This produced another dataframe with film names and ratings grouped by gender
# Filtering out movies that received less than 250 ratings
ratings_by_title=m1.groupby("title").size() 
active_titles=ratings_by_title[ratings_by_title>=250] # filtering movies with not enough 
# The indices of the active titles can be further used to select rows from mean_ratings
active_index=active_titles.index
# Filtering the mean ranings based on the 
mean_ratings=mean_ratings.loc[active_index]
# Looking at the top female rating 
top_femratings=mean_ratings.sort_values("F",ascending=False)
top_femratings.head()
# Finding the movies that are most divisive between men and women 
mean_ratings["diff"]=mean_ratings["F"]-mean_ratings["M"]
mean_ratings.sort_values("diff",ascending=False)[:10]
# To find movies preferred by men 
mean_ratings.sort_values("diff")
# Ratings' standard deviation by title
rating_std_by_title=m1.groupby("title")["rating"].std()
# Filtering by the active titles
rating_std_by_title=rating_std_by_title[active_index]
# Sorting in the descending ordering and selecting 10 first elements 
rating_std_by_title.sort_values(ascending=False)[:10] 
# Splittting the genre's string 
m1["genres"].str.split("|")
movies["genre"]=movies.pop("genres").str.split("|")
movies.head(3) # 
# If using exploded method; the resulting df would contain each of the movie name instances
movies_exploded=movies.explode("genre")
# Merging dfs together and grouping by genre
ratings_with_genre=pd.merge(pd.merge(movies_exploded,ratings),users)
ratings_with_genre.iloc[0]
# retrieving rating by genre
genre_ratings=(ratings_with_genre.groupby(['genre','age']))["rating"].mean()
genre_ratings=genre_ratings.unstack()  # getting a dataframe with ages as columns

# Importing the file containing the baby names
p_name=Path(r"C:\Users\User\Downloads\names\yob2024.txt")
names=["name","sex","birth"]
names_24=pd.read_csv(p_name,names=names)
# Looking at the total number of birthes in that year 
names_24.groupby("sex")["birth"].sum()
# Joining the data corresponding to all years into a single dataframe 
pieces=[]
for year in range(1880,2025):
    path=Path(f"C:\\Users\\User\\Downloads\\names\\yob{year}.txt")
    frame=pd.read_csv(path,names=names)
    frame["year"]=year
    pieces.append(frame)
# axis=0 rows axis taken by default 
data=pd.concat(pieces,ignore_index=True)
# aggregating the data by year and sex
total_births=data.pivot_table(values="birth",columns="sex",index="year",aggfunc="sum")
total_births.plot(title='Birth by sex and year')
total_births.tail()
# Adding prop column which would contain the proportion of children with the certain name
def add_prop(group):
    group['prop']=group['birth']/group['birth'].sum()
    return group 
names=data.groupby(['year','sex']).apply(add_prop)  
names.drop(['sex','year'],axis=1,inplace=True)
names.groupby(['year','sex'])['prop'].sum()
# Finding top 1000 names for each year and sex combination 
def get_top1000(group):
    return group.sort_values("birth",ascending=False)[:1000]
top1000=data.groupby(['sex','year']).apply(get_top1000)
top1000[(top1000.year==2024)&(top1000.sex=='M')][:10]
# Applying the same function on the grouped names
top1000=top1000.reset_index(drop=True)  # the current index is not added as a column to the dataframe
# Splitting 1000 names into boy and girl portions 
girl1000=top1000[top1000.sex=="F"]
boy1000=top1000[top1000.sex=="M"]
# Building pivot table by year and name
total_births=top1000.pivot_table(values="birth",index="name",columns="year",aggfunc="sum") 
total_births.info() # information about the dataframe
# Taking the subset of names from the columns
subset=total_births.loc[['John','Harry','Mary','Marilyn'],:]
subset.fillna(0,inplace=True)
subset=subset.T
subset.plot(subplots=True,figsize=(12,10),title="Number of birth per year") 
# Looking which proportion do the common names constitute in the total number of names
names=names.reset_index(drop=True)
names.head()
table=names.pivot_table(values="prop",index="year",columns="sex",aggfunc="sum") 
# Proportion of names represented by 1000 most commmon names
filter=names["name"].isin(top1000["name"])
names_pl=names[filter]  # 1000 most popular names 
# Creating a pivot table containing the aggregated proportion of the most coomon names per yera
t=names_pl.pivot_table(index="year",columns="sex",aggfunc="sum",values="prop")
t.plot(title="Proportion of the most common names", yticks=np.linspace(0,1.2,13))
# The number of distinct names; taken in order of popularity from highest to lowest
df=pd.merge(boy1000,names,on=["name","sex","year","birth"],how="inner") 
d2010=df[df["year"]==2010]
# The number of distinct names from the highest to lowest in the 50% of births
prop_sum=d2010["prop"].sort_values(ascending=False).cumsum()
prop_sum.searchsorted(0.5) # 116 element 
# By contrast in 1900 this number is much smaller
d1900=df[df["year"]==1900] 
prop_sum2=d1900.prop.sort_values(ascending=False).cumsum()
prop_sum2.searchsorted(0.5) # 24 names
# Applying these operations on the data grouped by year and sex
def get_quantile_count(group,q=0.5):
    g=group.prop.sort_values(ascending=False).cumsum()
    return g.searchsorted(q)
top1000=top1000.reset_index(drop=True)
top1000=pd.merge(names,top1000,how="inner") 
diversity=top1000.groupby(['sex','year']).apply(get_quantile_count) 
diversity=diversity.unstack() 
# Plotting the number of unique names corresponding to 50% of all given names
diversity.T.plot(title="The number of given names by year") 
# Looking at the last letter of the names
def get_lastletter(w):
    return w[-1]
# Series containing with the names' last letters
last_letter=names["name"].apply(get_lastletter)
last_letter.name="last_letter"
table=names.pivot_table("birth",index=last_letter,columns=['sex','year'],aggfunc="sum")
table=table.fillna(0)
# Selecting several representative years
subtable=table.reindex(columns=[1910,1960,2010],level="year") 
subtable.head() 
# Computing sum per year to conduct normalization 
letter_sum=subtable.sum() 
# Calculating proportion for each letter
letter_prop=subtable/subtable.sum()
# Plotting the distribution of end letters for both male and female names
fig,axes=plt.subplots(2,1,figsize=(10,6)) 
letter_prop["M"].plot(kind="bar",rot=0,ax=axes[0],title="Male")
letter_prop["F"].plot(kind="bar",rot=0,ax=axes[1],title="Female",legend=False) 
letter_prop=table/table.sum()
# Selecting the proportions corresponding to the specific years
dnys_ts=letter_prop.loc[['d','n','y'],'M'].T
dnys_ts.head()
# Using .plot method and making plot of the naming trends
dnys_ts.plot()
# Looking at the names which had bee preferred by the other gender
all_names=pd.Series(names["name"].unique())
lesley_like_names=all_names[all_names.str.contains("Lesl")]
# Filtering down just to those names
filtered=top1000[top1000["name"].isin(lesley_like_names)] 
filtered.groupby("name")["birth"].sum()
# Aggregating by sex and year 
table=filtered.pivot_table('birth',columns='sex',index='year',aggfunc='sum')
# Normalizing by sex and year
table=table.div(table.sum(axis="columns"),axis="index") 
table.head()
# Creating plots featuring the male/female distribution 
table.plot(style={"M":"k-","F":"k--"})

# The food database
food_db=Path(r"C:\Users\User\Downloads\database.json")
db=json.load(open(food_db))
len(db)
# Each single entry in db dictionary cotains data about a single food
db[0]['nutrients'][0]
# 'nutrients' is the list of dictionaries each of which correspond to single food
nutrients=pd.DataFrame(db[0]['nutrients'])
# When converting alist of dictionaries into a df; the columns to extract can be specified
info_keys=["description","group","id","manufacturer"]
info=pd.DataFrame(db,columns=info_keys) 
info.info() # Thus, we see missing data in the manufacturer column 
# Looking at the distribution of food groups using value_counts
pd.value_counts(info['group'])[:10]  # returning 10 first elements
# Assembling nutrients for each food into a single table
# Converting each list of nutrients into a single DataFrame
nutrients=[]
for rec in db:
    fnuts=pd.DataFrame(rec['nutrients'])
    fnuts['id']=rec['id']  # creating id column for further grouping 
    nutrients.append(fnuts)
nutrients[0]
# Concatenating dataframes together
nutr=pd.concat(nutrients,ignore_index=True) 
# Looking at the duplicate values in the df and droping them out 
nutr.duplicated().sum()  # the number of the duplicates
nutr=nutr.drop_duplicates()  # dropping the duplicated values
# Renaming columns present in both dataframes
colnames={'description':'food','group':'fgroup'}
info=info.rename(columns=colnames,copy=False)
colnames2={'description':'nutrient','group':'nutgroup'}
nutr=nutr.rename(columns=colnames2,copy=False)
# Merging the datasets with each other
ndata=pd.merge(nutr,info,on="id")
ndata.info() # looking at information about df
ndata.iloc[10000] # A row from the dataframe
# Plotting median values of food group and nutrient type
result=ndata.groupby(['nutrient','fgroup'])['value'].quantile(0.5)
result['Zinc, Zn'].sort_values().plot(kind="barh")
# idxmax() returns the index of the first occurence of the maximum value in pandas Series
by_nutrient=ndata.groupby(["nutgroup","nutrient"]) 
by_nutrient.size()
def get_maximum(x):
    return x.loc[x.value.idxmax()]
max_foods=by_nutrient[['value','food']].apply(get_maximum) 
# Making the values in the food column smaller
max_foods['food']=max_foods['food'].str[:50]
# Displaying the values for amino acids
max_foods.loc['Amino Acids'] 

# The voter data from the USA
p_voter=Path(r"C:\Users\User\Downloads\P00000001-ALL.csv")
# Reading the fec dataframe
fec=pd.read_csv(p_voter,low_memory=True)
fec.info()
# a sample record from the dataframe
fec.iloc[123456]
# Looking at the unique political candidates
unique_candidates=fec['cand_nm'].unique()
unique_candidates[2]  # The third candidate
# Dictionary of the candidates' party affilations
parties = {"Bachmann, Michelle": "Republican",
"Cain, Herman": "Republican",
"Gingrich, Newt": "Republican",
"Huntsman, Jon": "Republican",
"Johnson, Gary Earl": "Republican",
"McCotter, Thaddeus G": "Republican",
"Obama, Barack": "Democrat",
"Paul, Ron": "Republican",
"Pawlenty, Timothy": "Republican",
"Perry, Rick": "Republican",
"Roemer, Charles E. 'Buddy' III": "Republican",
"Romney, Mitt": "Republican",
"Santorum, Rick": "Republican"}
# Looking at the candidate names
fec["cand_nm"][123456:123461]
# Adding a party as a column
fec['party']=fec['cand_nm'].map(parties)
fec['party'].value_counts() # Value counts per party 
# The data contains both contributions and refunds 
(fec['contb_receipt_amt']>0).value_counts()
# Restricting the dataset to positive contributions
fec=fec[fec['contb_receipt_amt']>0] 
fec.head()
# Creating the subset of contributions only for Mitt Romney and Barack Obama
fec_mrbo=fec[fec['cand_nm'].isin(['Obama, Barack','Romney, Mitt'])] 
# Computing the total number of donations by occupation 
fec['contbr_occupation'].value_counts()[:10]
# Mapping same job names to their alias
occ_mapping = {
"INFORMATION REQUESTED PER BEST EFFORTS" : "NOT PROVIDED",
"INFORMATION REQUESTED" : "NOT PROVIDED",
"INFORMATION REQUESTED (BEST EFFORTS)" : "NOT PROVIDED",
"C.E.O.": "CEO"
}
# If no mapping provided return x
def get_occup(x):
    return occ_mapping.get(x,x)
fec['contbr_occupation']=fec['contbr_occupation'].map(get_occup) 
# Aggregating data by party and occupation 
by_occupation=fec.pivot_table('contb_receipt_amt',index='contbr_occupation',columns='party',aggfunc='sum',fill_value=0)
# Filtering groups to those who donated over 2 millions for the compain
over_2mil=by_occupation[by_occupation.sum(axis="columns")>2000000]
over_2mil # Looking at the dataframe
over_2mil.plot(kind='barh') 
# Looking at top donor occupations of obama and miller
def get_top_amounts(data,key,n=5):
    totals=data.groupby(key)['contb_receipt_amt'].sum()
    return totals.nlargest(n)
# Grouping the data by candidate
fec_mrbo.columns
grouped=fec_mrbo.groupby('cand_nm')
grouped.apply(get_top_amounts,'contbr_occupation',7)
grouped.apply(get_top_amounts,'contbr_employer',10)
# bucketing donation amounts
bins = np.array([0, 1, 10, 100, 1000, 10000,100_000, 1_000_000, 10_000_000])
labels=pd.cut(fec_mrbo['contb_receipt_amt'],bins)
# the second parameter are bins; the third parameter are the labels of these bins
fec_mrbo.columns
grouped=fec_mrbo.groupby(['cand_nm',labels]) 
grouped.size().unstack(level=0) # Unstacking the outer level
# Summing the contribution amounts and normalizing within groups
bucket_sums=grouped['contb_receipt_amt'].sum().unstack(level=0)
bucket_sums 
# Normalizing the sums
normed_sums=bucket_sums.div(bucket_sums.sum(axis="columns"),axis="index") 
normed_sums[:-2].plot(kind="barh")
# Donation statistcis by state
fec_mrbo.columns
grouped=fec_mrbo.groupby(["cand_nm","contbr_st"])
bucket_sums=grouped['contb_receipt_amt'].sum().unstack(level=0).fillna(0) # Unstacking the outer layer
totals=bucket_sums[bucket_sums.sum(axis="columns")>100000] 
totals.head()
# Calculating the percentage of the state donations for each candidate
percent=totals.div(totals.sum(axis="columns"),axis="index") 
percent.head(10)