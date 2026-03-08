# Importing the necessary libraries
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from datetime import datetime
from pathlib import Path
# Creating a line plot using pyplot library 
r=np.arange(10)
plt.plot(r)  
# plots in matplotlib are located within a figure object 
# a new figure can be created with plt.figure
fig=plt.figure()  # figsize parameter can be used to guaranteee that the figure has the size to aspect ratio as diserable
# adding subplots can be done using the .add_subplot method
ax1=fig.add_subplot(2,2,1)
ax2=fig.add_subplot(2,2,2)
ax3=fig.add_subplot(2,2,3)
# now the figure contains 3 subplots abd 4 places for the subplots
# axis objects have different methods associated with them that can be used to creates plots on them 
ax1.plot(np.random.standard_normal(50).cumsum(),color="black",linestyle="dashed")
# ; semicolon ca be put at the end of a line to supress the output
ax2.hist(np.random.standard_normal(100),bins=20,color="black",alpha=0.3);
ax3.scatter(np.arange(30),np.arange(30)+np.random.standard_normal(30),c="cyan",marker="*")  
# plt.subplots can be used to create a new figure and returns a Numpy array of created subplot objects
figure,axes=plt.subplots(2,3)
# the axes object can be indexed as 2D NumPy array 
axes[0,1].scatter(np.arange(10),np.arange(10))
# sharex and sharey parameters to adjust x or y axis ticks of the subplots 
# subplots adjust method can be used to control padding between the figures
fig,axes=plt.subplots(2,2)
for i in range(2):
    for j in range(2):
        axes[i,j].scatter(np.random.standard_normal(20),np.random.standard_normal(20)+1)
fig.subplots_adjust(wspace=0,hspace=0)  # removing space between the figures
# colors,markers and line styles
fig,axes=plt.subplots(1,2)
axes[0].plot(np.arange(20),np.arange(20)**2,linestyle='--',color="green")
axes[1].plot(np.random.standard_normal(20).cumsum(),linestyle="dashed",color="red",marker="o")
# Changing interpolation of the line plots
fig=plt.figure()
ax=fig.add_subplot(1,1,1)
data=np.random.standard_normal(30).cumsum()
ax.plot(data,color="black",linestyle="dashed",label="default")
ax.plot(data,color="blue",linestyle="dashed",drawstyle="steps-post",label="steps-post")
ax.legend()  
# Adding axis limit, label and axis ticks
fig,axes=plt.subplots()
axes.plot(np.random.standard_normal(1000).cumsum())
# set_xticks can be used to set the position of x ticks
# set_xtickslabels for setting the position of the labels on an axis
ticks=axes.set_xticks([0,250,500,750,1000])
labels=axes.set_xticklabels(["one","two","three","four","five"],rotation=30,fontsize=8)
# setting the label of x axis
lab=axes.set_xlabel("The number of steps")
tit=axes.set_title("My first plot")
# the set method on axis allows batch setting of properties
naming=axes.set(title="My first plot",xlabel="The number of stages")
# adding legends to matplotlib plots
# using label parameter
fig,ax=plt.subplots()
ax.plot(np.random.standard_normal(1000).cumsum(),color="black",label="one")
ax.plot(np.random.standard_normal(1000).cumsum(),color="blue",label="two",linestyle="dashed")
ax.plot(np.random.standard_normal(1000).cumsum(),color="blue",label="three",linestyle="dotted")
ax.legend(loc=2)  # legend method adds a legend to the plot 

# text function draws text at a given coordinates
ax.text(1000,-45,"It is the lowest point",family="monospace",fontsize=10) 
# annotations can draw both text and arrows arranged properly 
p=Path(r"C:\Users\User\Downloads\spx.csv")
fig,axis=plt.subplots()
d=pd.read_csv(p,index_col=0,parse_dates=True)
# selecting the data
spx=d['SPX']
axis.plot(spx,color='black')
# creating a list with the crisis data
crisis_data = [
(datetime(2007, 10, 11), "Peak of bull market"),
(datetime(2008, 3, 12), "Bear Stearns Fails"),
(datetime(2008, 9, 15), "Lehman Bankruptcy")
]
for date,label in crisis_data:
    axis.annotate(label, xy=(date,spx.asof(date)+75),xytext=(date,spx.asof(date)+225),arrowprops=dict(facecolor="black",headwidth=4,width=2,headlength=4),horizontalalignment="left", verticalalignment="top")
# setting the x and y limits
axis.set_xlim(["1/1/2007","1/1/2011"])
axis.set_ylim([600,1600])
axis.set_title("Important dates of 2008-2009 financial crisis")

#In order to add shapes to a plot the Patch objects can be created and then added to a plot using add_patch method
fig,ax=plt.subplots()
rectangle=plt.Rectangle((0.2,0.75),0.4,0.15,color="black",alpha=0.3)
circle=plt.Circle((0.7,0.2),0.15,color="blue",alpha=0.5)
triangle=plt.Polygon([[0.15,0.15],[0.35,0.4],[0.2,0.6]],color="green",alpha=0.5)
ax.add_patch(rectangle)
ax.add_patch(circle)
ax.add_patch(triangle)
# to save the figure the .savefig instance method can be used
fig.savefig("shapes.png")
# rc methods can be used to customize the default settings of matplotlib 
plt.rcParams  # the default parameters of the matplotlib 

# Integrated Pandas DataFrame and Series graphs
s=pd.Series(np.random.standard_normal(10).cumsum(),index=np.arange(0,100,10))
s.plot()  # creating a default line plot
# by default the index of pandas Series is plotted on the x axis; yet it can be disabled by using use_index=False
s.plot(use_index=False,xticks=np.arange(0,10))
# Dataframe's plot() plots each line as a separate column on the plot creating the legend automatically 
df=pd.DataFrame(np.random.standard_normal((10,4)).cumsum(axis=0),columns=['A','B','C','D'],index=np.arange(0,100,10))
plt.style.use("grayscale")
df.plot(title='The cumlative sum for standard normal distribution')
# Bar plots using default pandas functions
# .plt.bar and .plt.barh make vertical and horizontal barplots respectively 
fig,axes=plt.subplots(2,1) # creating two subplots
data=pd.Series(np.random.uniform(size=16),index=list('abcdefghijklpmno'))
# plotting the bar plots on the matplotlib objects
data.plot.bar(ax=axes[0],color="black",alpha=0.7,yticks=np.arange(0.0,1.1,0.1))
data.plot.barh(ax=axes[1],color="black",alpha=0.7,xticks=np.arange(0,1.1,0.1))
# With a dataframe barplots group each row value side by side 
df=pd.DataFrame(np.random.uniform(size=(6,4)),index=["one","two","three","four","five","six"],columns=pd.Index(["A","B","C","D"],name='Genus'))
df.plot.bar()
# Passing stacked=True would resul in bars stacked together
df.plot.barh(stacked=True)
p_tips=Path(r"C:\Users\User\Downloads\tips.csv")  # creating the path to the file destination 
# Reading up a dataframe
tips=pd.read_csv(p_tips)
tips.head()  # the df's head  
# pd.crosstab function is a convinient way to make tabulation by day and party size
party_counts=pd.crosstab(tips["day"],tips["size"])
party_counts=party_counts.reindex(['Thur','Fri','Sat','Sun'])
# removing one and six person parties
party_counts=party_counts.iloc[:,1:5]  
# normalizing the sum to 1
party_pct=party_counts.div(party_counts.sum(axis="columns"),axis="index") 
# Creating a stacked bar plot 
party_pct.plot.bar(stacked=True) 

# Visualization using seaborn 
# Calculating the tip percentage from the total bill
tips['tip_pct']=tips['tip']/(tips['total_bill']-tips['tip'])
tips.head()  # 5 first rows of the dataframe
# creating a barplot using seaborn 
sns.barplot(x='tip_pct',y='day',data=tips,orient='h',color='lightgreen')
# the bars represent the average values of tip_pct
# hue option enables additional column splitting based on a categorical variable
sns.barplot(x='tip_pct',y='day',data=tips,orient='h',hue='time')
# to switch between different plot appearences sns.set_style can be used
sns.set_style("whitegrid") 

# Histograms and Density plots
# Using .plot.hist method a histogram on the values can be made
tips['tip_pct'].plot.hist(bins=50,color='orange',yticks=np.arange(0,90,5))  # showing frequency using histogram
# The distribution of data is often estimeted using normal distribution 
tips['tip_pct'].plot.density()  # creating a density plot
# building histograms using seaborn 
comp1=np.random.standard_normal(200)
comp2=10+2*np.random.standard_normal(200)
values=pd.Series(np.concatenate([comp1,comp2]))  
sns.histplot(values,bins=100,color="black")  

# Scatter or Point Plots
macro_p=Path(r"C:\Users\User\Downloads\macrodata.csv")
macro=pd.read_csv(macro_p)  
# selecting data columns from macro 
data=macro[["cpi","m1","tbilrate","unemp"]] # selecting multiple columns from a dataframe
trans_data=np.log(data).diff().dropna() # looking at the growth rate
trans_data.tail()  # observing initial rows of the dataframe
# Using seaborn's regplot method we get a scatter plot and a fitted regression line to it
ax=sns.regplot(x='m1',y='unemp',data=trans_data,color='black')
ax.set_title("Changes log(m1) versus log(unemp)")
# Scatter plot matrix contains scatter plot representing each variable
# Seaborn pairplot function can be used to create a pairplot in seaborn 
sns.pairplot(data=trans_data,diag_kind="kde",plot_kws={"alpha":0.2}) 

# Faceted plots can be built using seaborn's .catplot function 
sns.catplot(x="day",y="tip_pct",hue="time",col="smoker",kind="bar",data=tips[tips['tip_pct']<1]) 
# kind specifies the type of the plot
# x,y-variables on the axis; hue-additional variable for separation 
# col,row = parameter determining the column row values of the facet grid
# data specifies the data for the plot
# Faceted plots can be built using seaborn's .catplot function 
sns.catplot(x="day",y="tip_pct",row="time",col="smoker",kind="bar",data=tips[tips['tip_pct']<1]) 
# adding row in the facet grid corresponding to the time
# adding column in the facet grid corresponding to the smoker=True/smoker=False
# catplot also supports other plot types which might be useful depending on data to display 
sns.catplot(x="tip_pct",y="day",kind="box",data=tips[tips['tip_pct']<1])  
