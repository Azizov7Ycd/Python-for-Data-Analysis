# Importing the necessary libraries
import pandas as pd
import numpy as np 
import patsy
import statsmodels.api as sm 
import statsmodels.formula.api as smf
from statsmodels.tsa.ar_model import AutoReg
from pathlib import Path
from sklearn.linear_model import LogisticRegression
from sklearn.linear_model import LogisticRegressionCV
from sklearn.model_selection import cross_val_score
# The point of contact between pandas and modeling libraries are ususally NumPy arrays
data = pd.DataFrame({'x0': [1, 2, 3, 4, 5], 'x1': [0.01, -0.01, 0.25, -4.1, 0.],'y': [-1.5, 0., 3.6, 1.3, -2.]})
data.columns
# to_numpy method can be used to turn pandas dataframe into numpy array 
n1=data.to_numpy() 
# To convert NumPy array back to a dataframe one could pass the NumPy object with the optional columns names
df2=pd.DataFrame(data.to_numpy(),columns=["A","B","C"])
# to_numpy method is intended to be used when the data is homogenous; if the data is heterogenous ndarray would be returned
df3=data.copy()
df3['strings']=['a','a','b','c','c']
df3.head()  # looking at first 5 rows in the dataframe
# if it is necessary to select a subset of columns; then loc indexing should be combined with to_numpy()
data.loc[:,['x0','x1']].to_numpy()
# Encoding categorical data with dummy variables
data['category'] = pd.Categorical(['a', 'b', 'a', 'a', 'b'],categories=['a', 'b'])
# Getting the dummy representation of the category column 
dummies=pd.get_dummies(data['category'],prefix="category")
# Now we can drop the original category column and join the dummy variables with the original dataframe
data_with_dummies=data.drop('category',axis=1).join(dummies)
# dropping the category column and joing the dummy variables to the dataframe
data = pd.DataFrame({'x0': [1, 2, 3, 4, 5],'x1': [0.01, -0.01, 0.25, -4.1, 0.],'y': [-1.5, 0., 3.6, 1.3, -2.]}) 
# Patsy uses formula like y=x0+x1 to create so-called design matrices from the data 
y,X=patsy.dmatrices('y~x1+x0',data)
#  Now we have the target data
y  # the predictor variable
X  # design matrx containing intercept as well as x1,x0 coefficients
# Patsy's Design Matrix instances are NumPy arrays with additional metadata
np.asarray(y)
np.asarray(X)
# The Intercept term can be supressed by adding 0 to the model 
y,X=patsy.dmatrices('y~x0+x1',data)
patsy.dmatrices('y~x0+x1',data)[1]  # DesignMatrix containing the coefficients
# This Patsy output can be used to compute solutions of the linear regression model 
coef,resid,_,_=np.linalg.lstsq(X,y)
# Coefficients of the linear model 
# design_info contains information about the model's metadata
coef=pd.Series(coef.squeeze(),index=X.design_info.column_names) 
# Patsy also determines formula written in the form of strings 
y,X=patsy.dmatrices('y~x0+np.log(np.abs(x1)+1)',data)
# Creating a DesignMatrix object with a log normalized column 
# Standartizing to mean 0 and variance 1
# Centering: substracting the mean 
# Patsy has built-in functions for these purposes
y,X=patsy.dmatrices('y~standardize(x0)+center(x1)',data)
# patsy build_design_matrices function can apply transformations on the new data using info saved from the original in-sample dataset
new_data = pd.DataFrame({'x0': [6, 7, 8, 9],'x1': [3.1, -0.5, 0, 2.3],'y': [1, 2, 3, 4]})
new_X=patsy.build_design_matrices([X.design_info],new_data)
# For column addition those columns must be wrapped using I symbol 
y,X=patsy.dmatrices('y~I(x0+x1)',data)
# Categorical Data in Patsy=> is automatically converted into dummy variables
data = pd.DataFrame({'key1': ['a', 'a', 'b', 'b', 'a', 'b', 'a', 'b'],'key2': [0, 1, 0, 1, 0, 1, 0, 0],'v1': [1, 2, 3, 4, 5, 6, 7, 8],'v2': [-1, 0, 2.5, -0.5, 4.0, -1.2, 0.2, -1.7]})
y,X=patsy.dmatrices('v2~key1',data)
# If the intercept would be omitted then the columns from each category would be included in the design matrix
y,X=patsy.dmatrices('v2~key1+0',data)  
# Numerical columns can be interprted as categorical with C function 
y,X=patsy.dmatrices('v2~C(key2)',data)
# If using myultiple categorical columns in the data
data['key2']=data['key2'].map({0:'zero',1:'one'})
y,X=patsy.dmatrices('v2~key1+key2',data)
# interaction terms like key1:key2 may be included in ANOVA models
y,X=patsy.dmatrices('y~key1+key2+key1:key2',data)

# Stamodels for estimatimg linear models
# Linear models in statmodels can be accessed through two interfaces: array_based and formula_based
# Creating random number generator to make an example reproducible
rng=np.random.default_rng(seed=12345)
def dnorm(mean,size,variance):
    if isinstance(size,int): 
        size=size,
    return mean+np.sqrt(variance)*rng.standard_normal(*size)
N=100
x=np.c_[dnorm(0,N,0.4),dnorm(0,N,0.6),dnorm(0,N,0.2)]    
eps=dnorm(0,N,0.1)
beta=[0.1,0.3,0.5]
y=np.dot(x,beta)+eps
# Looking at the linear regression model
x[:5] 
y[:5]  # the x and y values for the linear regression 
# .add_constant function can add an intercept column to the existing matrix
x_model=sm.add_constant(x)
x_model[:5]  # depicting first 5 rows of the dataframe
# sm.OLS can fit ordinary list square linear regression to the data
model=sm.OLS(y,x)
# fit() method on the regression models returns the estmated model results
results=model.fit()
results.params  # parameters of the linear regression: 3 coefficients
# .summary() method can return the detailed diagnostic output of the model 
print(results.summary())    
# Suppose that we have the model parameters in the form of dataframe 
data=pd.DataFrame(x,columns=['col1','col2','col3'])
# From dataframe we can use statsmodels formula API 
results=smf.ols('y~col1+col2+col3',data).fit()
results.params  # parameters of the linear regression model 
results.tvalues  # tvalues corresponding to the model 
# The estimated values can be predicted given the model parameters
results.predict(data[:5])  
# Simulating data using autoregressive model 
init_x=4
values=[init_x,init_x]
N=1000
b0=0.8
b1=-0.4
noise=rng.normal(loc=0,scale=0.1,size=1000)
for i in range(N):
    new_x=values[-1]*b0+values[-2]*b1+noise[i]
    values.append(new_x) 
# if the number of lags is not known the model with the greater MAXLAGS parameter can be fitted
MAXLAGS=2
model=AutoReg(values,MAXLAGS)
results=model.fit()
# parameters of the autoregressive model 
results.params  
# Scikit-learn library 
tr_p=Path(r"C:\Users\User\Downloads\train.csv")
test_p=Path(r"C:\Users\User\Downloads\test.csv")
# Reading from the dataframes
test=pd.read_csv(test_p) 
train=pd.read_csv(tr_p) 
# Looking for the missing data
train.isna().sum()  
test.isna().sum()
# Doing computation based on the age; taking age median as the value for NA imputation 
imp=test['Age'].median()
train['Age']=train['Age'].fillna(imp)
test['Age']=test['Age'].fillna(imp)
# Adding isFemale as an encoded version of sex column
train['IsFemale']=(train['Sex']=="female").astype(int)
test['IsFemale']=(test['Sex']=="female").astype(int)
# Specifying the predictors
predictors=['Pclass','IsFemale','Age']
# Taking the predictors from the dataset
x_train=train[predictors].to_numpy()
x_test=test[predictors].to_numpy()
y_train=train['Survived'].to_numpy()
y_train[:5]  # the first five elements from the data
# Creating the model instance from sklearn using logistic regression 
model=LogisticRegression()
# Fitting the model 
model.fit(x_train,y_train)
# Making prediction on test data
y_predict=model.predict(x_test)

# Cross-validation can be used to improve the prediction on the unknown data
model_cv=LogisticRegressionCV(Cs=10)
model_cv.fit(x_train,y_train)
# cross_val_score function can be used for conducting cross-validation manually 
model=LogisticRegression(C=10)
score=cross_val_score(model,x_train,y_train,cv=4)
score  # obrtaining the scores of logistic regression
