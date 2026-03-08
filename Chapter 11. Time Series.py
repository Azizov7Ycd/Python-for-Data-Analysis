# Importing the necessary libraries
import numpy as np
import pandas as pd
# Python standard library icludes data for date and time data
from datetime import datetime
from datetime import timedelta
from pandas.tseries.offsets import Hour,Minute
from pandas.tseries.offsets import Day,MonthEnd
import pytz
now=datetime.now()
type(now) # the datetime type object 
# Retrieving the year, month and day from the datetime object 
now.year,now.month,now.day
# datetime has both date and time down to the microseconds
#datetime delta represents the temporal difference between two time objects
delta=datetime(2022,11,23)-datetime(2018,3,14)
type(delta) #datetime.timedelta object
delta  # the difference between two time objects
delta.days # the time difference in days
# .timedelta object can be added or substracted from the datetime object 
start=datetime(2012,5,16)
t1=start+timedelta(days=12)
# The datetime objects can be formaed using str() function or .strtime method
ti=datetime(2021,3,12)
# converting datetime object into a string 
str(ti) 
# format code for converting datetime into the string
ti.strftime("%Y-%m-%d")  
# Converting strings into dates using datetime.strptime method
# The same strings can be used here
value="2011-08-11"
da=datetime.strptime(value,"%Y-%m-%d")
datestrs = ["7/6/2011", "8/6/2011"]
[datetime.strptime(d,"%d-%m-%Y") for d in datestrs] 
# pandas.to_datetime parses many kids of data representations
datestrs = ["2011-07-06 12:00:00", "2011-08-06 00:00:00"]
pd.to_datetime(datestrs) 
# to_datetime method also handles values that need to be considered missing 
idx=pd.to_datetime(datestrs+[None])
idx[2] # the third element of the index; NaT is Pandas null value for timestamp data
pd.isna(idx) # the third element is NA object 
# Time Series basics
# Basic type pandas Series indicated by timestamps
dates = [datetime(2011, 1, 2), datetime(2011, 1, 5),datetime(2011, 1, 7), datetime(2011, 1, 8),datetime(2011, 1, 10), datetime(2011, 1, 12)]
ts=pd.Series(np.random.standard_normal(6),index=dates)
ts[:3] # first three elements
ts.index # DatetimeIndex 
# While adding two Series the alignment is conducted on the timedata data
ts+ts[::2] # adding 2 Series with each other 
# Numpy stores timestamps as datetime64 datatype at the nanoseconds resolution 
ts.index.dtype
# scalar values from DateTime index are pandas Timestamp objects
stamp=ts.index[0]
stamp # Timestamp object 
# Selcting data in time series
ind=ts.index[2]
ts[ind]   # selecting the third index and the corresponding element 
# It is also possible to pass a string which is interpretable as the data
ts['2011-01-02'] 
# For long strings a year or year+month can be passed to select long substrings of data
long_ts=pd.Series(np.random.standard_normal(1000),index=pd.date_range("2000-01-01", periods=1000))
long_ts["2001-09"] # selecting year and month for slicing 
# slicing with datetime objects works as well 
long_ts[datetime(2011,8,11):]
long_ts[datetime(2008,11,2):datetime(2008,11,13)]
# Ranging with timestamps not present in the Series is also possible
ts
# To perform range query one could slice with stamps not present in the Series
ts
ts["2011-01-06":"2011-01-15"] 
# truncate method slices the pandas Series between two dates
ts.truncate(after="2011-01-06") 
# The same holds to the dataframes
dates = pd.date_range("2000-01-01", periods=100, freq="W-WED")
long_df=pd.DataFrame(np.random.standard_normal((100,4)),index=dates,columns=["Colorado","Texas","New York","Ohio"])
long_df.loc["2001-04"] 
# Time Series with duplicate indices
# If there are multiple observations falling onto the same timestamp
dates = pd.DatetimeIndex(["2000-01-01", "2000-01-02", "2000-01-02","2000-01-02", "2000-01-03"])
dup_ts=pd.Series(np.arange(5),index=dates)
# Using is_unique property we can check that the index is not unique
dup_ts.index.is_unique
# Indexing will now produce either the scalra values or slices
dup_ts["2000-01-02"] # slice
dup_ts["2000-01-03"] # scalar value
grouped=dup_ts.groupby(level=0)
grouped.mean()
grouped.count() 
# By calling resample the timeseries can be changed to the daily frequency
resampler=ts.resample("D")
resampler
# the string "D" is interpreted as daily frequency
# pd.data_range is responsible for creating index object based on a particular frequency
index=pd.date_range("2011-03-07","2011-07-18")
index[:5]  # the corresponding index object 
# By default date_range generates daily timestamps
# If passing only start or end date the number of periods needs to be specified
ind2=pd.date_range(start="2022-03-15",periods=20)
ind3=pd.date_range(end="2015-06-18",periods=15)
# using freq parameter we can specify the frequency of dates within the interval 
ind4=pd.date_range("2020-09-11","2020-11-13",freq="D")
# date_range preserves the time of the start and end timestamps
pd.date_range("2011-09-18",periods=11)
# normalize parameter can be used to normalize the data by midnight as convention 
pd.date_range("2012-05-02 13:45:23", periods=10, normalize=True)
# Frequencies and date offsets in Pandas are composed of base frequency and multiplier
hour=Hour()
# Defining a multiple of an offset by passing an integer
four_hours=Hour(4)
four_hours
# Using string alias for frequency 
ind=pd.date_range("2011-09-13","2012-05-06",freq='4H') 
# Many offsets can be combined by addition 
Hour(2)+Minute(29)
# strings like '1h30min can be passed as frequency strings as well
in1=pd.date_range('2011-09-12',periods=20,freq='1h30min')
# the useful frequency class is WOM (week of the month)
monthly_dates=pd.date_range("2012-07-18","2015-11-13",freq="WOM-2TUE")
list(monthly_dates)
#Shifting (leading and lagging data)
ts=pd.Series(np.random.standard_normal(4),index=pd.date_range("2001-01-11",periods=4,freq="4M"))
ts
# shift method for doing shifts forward and backward leaving the data unmodified; yet changing the index
ts.shift(2)
ts.shift(-2)
# missing data is introduced either at the beginning or at the end of time series
# common use is computing % change of time series columns from the dataframe
# ts/ts.shift(1)
# the frequency parameter can be passed to shift to change the set frequency of time stamp
ts.shift(-2,freq='M')  # shift is applied elementwise
ts.shift(3,freq='90T') # T symbol is the same as minute 
# freq indicates the offset to apply to the timestamps
# pandas date offsets can be also used with datetime and timestamp objects
now=datetime(2004,8,11)
now+3*Day()  # the data 3 days after that 
# if using anchored offset 
now+MonthEnd(2)
# Anchored datasets can explicitly roll datasets by using .rollforward() or .rollback() methods
offset=MonthEnd()
offset.rollforward(now)
offset.rollback(now)
# Using data set offsets with groupby 
ts=pd.Series(np.arange(20),index=pd.date_range('2011-09-11',periods=20,freq='W'))
ts # the eries with set data index
ts.groupby(MonthEnd().rollforward).mean()

# Management of timezones in Python 
pytz.common_timezones[:5]
# To get timezone object from pytz, use pytz.timezone
tz=pytz.timezone("America/New_York") 
# methods in pandas will accept either time zone names or this objects
dates=pd.date_range("2012-03-09",periods=10,freq='4M')
ts=pd.Series(np.random.standard_normal(len(dates)),index=dates)
ts[:4] 
# the index tz field is now None
print(ts.index.tz)
# date_range can be generated with time zones set
ts2=pd.date_range("2011-09-11",periods=14,tz='UTC')
# tz_localize method can be used to cobvert naive date ranges to localized ones
ts_utc=ts.tz_localize("UTC")
ts_utc.index # index of Pandas Series
# using tz_convert may help converting from one tz to the other
ts_utc.tz_convert('America/New_York')
# Localizing to US Eastern time and then converting o UTC or Berlin/Europe time
ts_eastern=ts.tz_localize("America/New_York")
ts_eastern.tz_convert("UTC") # converting to UTC time
ts_eastern.tz_convert("Berlin") # converting to Berlin time 
# tz_localize and tz_convert are also instance methods on DateTimeIndex
ts.index.tz_localize("Asia/Shanghai")
# Converting timestamp objects from one zone to another
stamp=pd.Timestamp("2011-03-14 5:00")
stamp_utc=stamp.tz_localize("utc")
stamp_utc.tz_convert("America/New_York")
# it is also possible to pass a time zone when creating a time stamp 
stamp_moscow=pd.Timestamp("2011-03-12 4:00",tz="Europe/Moscow")
# the data is stored in the Unix epoch 
stamp_utc.value
# so changing the time zone doesn't change the data
stamp=pd.Timestamp("2011-03-11 01:30",tz="US/Eastern") 
stamp+Hour() # DST transitions are respected 
stamp = pd.Timestamp("2012-11-04 00:30", tz="US/Eastern")
stamp+2*Hour() 
# operations between different time zones
# if combining two series of different time zones=> the result would be in UFC
dates=pd.date_range("2012-03-17 09:30",periods=10,freq='B')
dates[:5]
ts=pd.Series(np.random.standard_normal(len(dates)),index=dates) 
type(ts)
ts1=ts[:7].tz_localize("Europe/London")
ts2=ts[2:].tz_localize("Europe/Moscow")
result=ts1+ts2
result.index # index of theresulting Series

# Periods and period arithmetic
p=pd.Period("2011",freq="A-DEC")
# Adding and substracting integers from periods has effect on shifting their frequency 
p+2  # Adding elements to the period
p+5
# The difference between two periods with the same frequency is the difference between them as data offset 
pd.Period("2014",freq="A-DEC")-p
# Regular ranges of periods can be constructed with pd.period_range function 
# If the periods have the same data units they can be substracted from each other 
# Constructing ranges of periods 
periods=pd.period_range("2001-01-03","2004-05-09",freq="M") 
periods # Printing the period range 
