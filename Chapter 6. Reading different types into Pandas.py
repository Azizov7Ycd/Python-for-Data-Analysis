# Importing the necessary libraries
from pathlib import Path 
import pandas as pd
import numpy as np
import sys
import csv
import json
from bs4 import BeautifulSoup
import lxml
import html5lib
from lxml import objectify
import os 
import requests
import sqlite3
import sqlalchemy as sqla
# Reading csv file 
p1=Path(r'C:\Users\User\Downloads\ex1.csv')
# Using .read_csv() to read this comma delimited file
df=pd.read_csv(filepath_or_buffer=p1)
# If a file doesn't have a header there are several options to read it: either the defaut row and column names are assigned or these names are specified by us]
p2=Path(r"C:\Users\User\Downloads\ex2.csv")
df2=pd.read_csv(filepath_or_buffer=p2, header=None) # if specifying header=None the default header is being assigned 
# names parameter can be used to specify the column names of the result 
df2=pd.read_csv(filepath_or_buffer=p2,names=['a','b','c','d','message'])
df2
# index_col parameter can be used to specify the indeces of a dataframe 
names=['a','b','c','d','message']
df2=pd.read_csv(filepath_or_buffer=p2,names=names,index_col="message")
df2  # creating a dataframe with the data 
# It is also possible to create hierarchical indexing
pa=Path(r"C:\Users\User\Downloads\csv_mindex.csv")
dataframe=pd.read_csv(filepath_or_buffer=pa,index_col=['key1',"key2"]) # thus a dataframe with hierarchical indexing was created
# separator can be specified to read the csv data with separators different than comma
# regular expressions can also be passed as delimiters
p3=Path(r"C:\Users\User\Downloads\csv_mindex.csv")
df_=pd.read_csv(filepath_or_buffer=p3,sep="\s+")
# skiprows enables skipping the rows possessing no interest while reading 
p4=Path(r"C:\Users\User\Downloads\ex4.csv")
skip_df=pd.read_csv(filepath_or_buffer=p4,skiprows=[0,2,3])
skip_df  # the lines having no relation to a dataframe were skipped

# Handling missing data in the read files
p5=Path(r"C:\Users\User\Downloads\ex5.csv")
# Empty cells and NA cells would result in NA values in pd.Dataframe
res=pd.read_csv(filepath_or_buffer=p5)
res
mask=pd.isna(res) # this mask returns True/False on NA not NA positions
# na_values defaul is a list of strings; contains additional values to be recognized as NA
res1=pd.read_csv(filepath_or_buffer=p5,na_values="NULL")
res1
# The default value respresentation can be disabled using keep_default_na 
res2=pd.read_csv(filepath_or_buffer=p5,keep_default_na=False)
res2.isna()  # The empty values and NA values are not transferred to NaN in this case
# Alternatively one could combine switch off keep_default_na and na_values
res3=pd.read_csv(filepath_or_buffer=p5,keep_default_na=False,na_values=['NA'])
# Different sentinels can be specified for each column as a dictionary
sentinels={"message":['foo','NA'],"something":["two"]} # the dictionary of NA values
res4=pd.read_csv(filepath_or_buffer=p5,keep_default_na=False,na_values=sentinels)
res4  # specifying NA values for each column 

# Reading bigger files
pd.options.display.max_rows=10
p6=Path(r"C:\Users\User\Downloads\ex6.csv")
# nrows parameter can be used to read only a small number of rows from a file
big_frame=pd.read_csv(filepath_or_buffer=p6,nrows=10)
big_frame # reading only 10 first rows
# TextFileReader allows iteration; chunksize is the number of rows
chunker=pd.read_csv(filepath_or_buffer=p6,chunksize=1000) # each chunk contains 1000 rows
tot=pd.Series([],dtype='int64')
for piece in chunker:
    tot=tot.add(piece['key'].value_counts(),fill_value=0)
# Sorting values in the descending order 
tot.sort_values(ascending=False) 
# Data can be also written in the .csv format
data=pd.read_csv(filepath_or_buffer=p5,index_col='message')
data  
# Using pandas to_csv method a comma delimited file can be written from a dataframe
data.to_csv("out.csv")
# We can specify other separators; as well as transfer data to a console
data.to_csv(sys.stdout,sep="|")
# Missing value appear as empty strings in the output
# These empty values may be denoted by other sentinels
data.to_csv(sys.stdout,sep='|',na_rep='NULL')
# Both column label and index can be disabled=> both header and index
data.to_csv(sys.stdout,index=False,header=False)
# one could also write a subset of columns in a specified order
data.to_csv(sys.stdout,sep=",",index=False,columns=['a','b','c'])
# specifying the columns

# for any file with a single character delimiter python's built-in csv module can be used
p7=Path(r"C:\Users\User\Downloads\ex7.csv") 
# opening csv file by csv built-in functions
f=open(p7) 
# creating a reader object and reading data from it
reader=csv.reader(f)
# printing line from the reader
for line in reader:
    print(line)
# closing the file
f.close() 
# We could read a file into a list of lines as well 
with open(p7) as f:
    l=list(csv.reader(f))    # we get a list of lists whereby each of this lists corresponds to a row
# the lines can be then split into headerlines and data lines
header,val=l[0],l[1:]  # header and data lines 
# creating a dictionary using dictionary comprehension
data_dict={h:v for h,v in zip(header,zip(*val))}
data_dict  # creating a dictionary whereby each column index corresponds to a key; and value tuple corresponds to the data in the column 

# A simple subclass can be defined to define a new format with specified terminator, separator and quoting convention 
class my_dialect(csv.Dialect):
    lineterminator="\n"
    delimiter=";"
    quotechar='"'
    quoting=csv.QUOTE_MINIMAL
# We can specify the dicalect in the reader object
f=open(p7)
reader=csv.reader(f,dialect=my_dialect)
for l in reader:
    print(l) # writing the lines from a reader
f.close()
# It is also possible to specify the parameters as keywords without necessity to define a subclass
# csv.writer can be used to write the delimited files manually 
with open("my_csv_data","w") as f:  # opening a file in writing mode 
    writer=csv.writer(f,dialect=my_dialect)
    writer.writerow(('a','b','c'))
    writer.writerow(('1','2','3'))
    writer.writerow(('1','2','3'))  

# Reading JSON files in Python 
obj = """
{"name": "Wes",
"cities_lived": ["Akron", "Nashville", "New York", "San Francisco"],
"pet": null,
"siblings": [{"name": "Scott", "age": 34, "hobbies": ["guitars", "soccer"]},
{"name": "Katie", "age": 42, "hobbies": ["diving", "art"]}]
}
"""
# In order to read JSON files the json built-in Python library can be used
res=json.loads(obj)
res # a dictionary like object is produced
# json.dumps on the other hand converts a Python object into JSON file
js=json.dumps(res)
# a dictionary-like object read from json file can be easily converted to a pandas.DataFrame
sibl=pd.DataFrame(res['siblings'],columns=['name','age'])
# pandas has read_json function which allows converting json file into a dataframe
p_json=Path(r"C:\Users\User\Downloads\fdic_failed_bank_list.html")
sibl2=pd.read_json(p_json) # reading json files
# conversevely it is possible to export any dataframe to a JSON file using to_json function 
datafr=pd.DataFrame({'a':[1,15,80],'b':[13,-20,5],'c':[-1,-7,16]})
datafr.to_json(sys.stdout) # exporting a dataframe to a JSON file
# pandas.read_html() returns a result being a list of DataFrame objects
table=pd.read_html(p_json)
# looking at the table's length 
len(table)  # only one table in the data 
failures=table[0]
failures.head()  # the dataframe's head
close_timestaps=pd.to_datetime(failures['Closing Date'])
close_timestaps.dt.year.value_counts() # the number of banks failed per year
# Parsing XML with lxml.objectify 
p_xml=r"C:\Users\User\Downloads\Performance_MNR.xml"
# using lxml objectify to parse though a XML file
with open(p_xml) as f:
    parsed=objectify.parse(f)
# reriving a root of this file
rootnode=parsed.getroot()
# populating a dictionary of tag names to data values
data=[]
skip_fields=["PARENT_SEQ", "INDICATOR_SEQ","DESIRED_CHANGE", "DECIMAL_PLACES"]
for elt in rootnode.INDICATOR:
    el_data={}
    for child in elt.getchildren():
        if child.tag in skip_fields:
            continue
        el_data[child.tag]=child.pyval
    data.append(el_data)
# Lastly converting a list of dictionaries into a df 
df=pd.DataFrame(data)
# One way to store DataFrame data is the pickle format
# pandas objects all have to_pickle method that writes the data to a pickle format
p1=Path(r'C:\Users\User\Downloads\ex1.csv')
frame=pd.read_csv(p1)
# each pandas object can be pickled for storage into a pickle format
frame.to_pickle("frame_pickle")
p_pickle=r"C:\Users\User\OneDrive\Dokumente\Python Projects\Python for Data Science\frame_pickle"
# reading the pickled format
dframe=pd.read_pickle(p_pickle)

# Reading Microsof Excel files
# pandas.read_excel built-in function enables reading Excel documents
# Creating Pandas Excel file by passing path to .xls or .xlsx file 
p_xlsx=Path(r"C:\Users\User\Downloads\ex1.xlsx")
xlsx=pd.ExcelFile(p_xlsx)
# Looking at the sheet names in this file
xlsx.sheet_names  # only one 'Sheet1' present
# Parse method can be then used to xlsx data into a dataframe 
xlsx.parse(sheet_name='Sheet1',index_col=0)  # index_col argument can be used to indicate a column of an Excel sheet
# An alternatily to Pandas Excel files may be rd.read_excel function returning a dataframe from an Excel table
frame=pd.read_excel(p_xlsx,sheet_name='Sheet1',index_col='message')
fr=frame.drop(columns='Unnamed: 0')
# To store Python dataframe as an Excel File to_excel method can be used
fr.to_excel("my_excel.xlsx")
# storing our dataframe in the form excel file

# HDF=> hierarchical data format; for storing large data arrays
# Creating an example dataframe
frame=pd.DataFrame({'a':np.random.standard_normal(100)}) 
# Storing data as HDF object
store=pd.HDFStore("my_hdfdata.h5")
store['obj1']=frame
store["obj1_col"]=frame["a"]
store  # HDF storage
# Object stored in HDF file can be retrieved in the similar dictinary-like API 
store["obj1_col"]
# HDF has two storage schemas:"fixed" and "table"
# The second option is generally slower; yet it supports special query
store.put("obj2",frame,format="table")  # saving the file using table option 
store.select("obj2", where=['index>=10 and index<=15'])  # quering using the default HDF query 
# pandas to_hdf function gives a shortcut of the previously described functions 
frame.to_hdf("ny_hdf.hdf","obj3",format="table")
pd.read_hdf("ny_hdf.hdf","obj3",where=["index<5"]) 
# deleting the created HDF file
os.remove("ny_hdf.hdf")

# Interacting with Web APIs
url = "https://api.github.com/repos/pandas-dev/pandas/issues"
resp=requests.get(url)
# Looking if the data retrieval was successful
resp.raise_for_status()
resp  # the data retrieval was successful 
# the json() method will return a json file as a dictionary or list depending on the file format
data=resp.json()
data[0]['AGENCY_NAME']  # returns the name of an agency 
# Building SQLite3 database using Pythons built-in sqlite driver
# SQLAlchemy=> Python SQL toolkit that abstracts the differences betweem SQL databases
db=sqla.create_engine("link")
# pandas read_sql function can be used to read the SQL databses
