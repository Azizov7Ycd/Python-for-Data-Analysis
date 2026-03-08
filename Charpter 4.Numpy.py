# Comparison between Python list and Numpy array 
import numpy as np
import random
import matplotlib.pyplot as plt 
import timeit 
# Creating a standart list and NumPy array
my_array=np.arange(100000)
my_list=[x for x in range(100000)]
# Applying the multiplication on the Python list and Python array 
timeit.timeit(stmt='my_array_2=my_array*2',setup='import numpy as np;my_array=np.arange(10000)')
timeit.timeit(stmt='my_list_2=[x*2 for x in my_list]',setup='my_list=[x for x in range(10000)]') 

# Using NumPy arrays for math operations
ar1=np.array([[1,-4,56],[7,8,-19]])
# Math iperations on data inplace
ar1*10
# Math operations on data inplace
ar1+ar1
# Shape and dtype attribute enable looking at the array's ahape and the datatype the array is made from 
ar1.dtype  # int64
ar1.shape  # (2,3)
# Any sequence like object may be converted into a NumPy array 
data1=[1,2,3,4]
d1=np.array(data1)
# The nested sequnces yield multidimensional arrays
data2=[[1,2,3,4],[5,6,7,8]]
d2=np.array(data2)
# The dimensiones of the d2 object
d2.ndim  # 2 dimensions for this array
d2.dtype
# Creating a ndarrays of 1s or 0s
# Numpy array of 0s
np.zeros((9,4))
# Numpy arrays of 1s
np.ones((3,7))
# Numpy empty will create an array without specifying a specific type
np.empty((2,3,3))
# Numpy range returns a Numpy array instead of a list 
np.arange((3))
# The astype() method can be used to transform a dataframe from one type to the other
array=np.array([1,2,3,4,5])
array.astype('float64')  # Transferring an array from one type to the other
# While converting floating points into integers the floating part will be truncated
a=np.array([1.7,8.3,-4.5])
a.astype('int64') # Converting floating points into integers
# If you have an array of strings representing numbers; you can convert them using astype into a numeric form 
numeric_strings=np.array(["1.25","-4.7","5.3"],dtype=np.bytes_)
numeric_strings.astype("float64")  # Creating floats from the string points
# Yet there are other Numpy dtype attributes for e.g
int_array=np.arange(1,10)  # As default random.range function 
# star(inclusive); stop(exclusive); step
calibers=np.array([9.2,8.4,2.3,7.6], dtype='float64')
calibers.astype(int_array.dtype)
# Vectorization enable easy operation on the NumPy data types
b=np.array([[1,2,8],[8,19,3]])
# Taking the square value of an array
b*b  # the ^2 value
# Substracting one array from the other
b-b
# Operations with scalars propagate the scalar along the array 
1/b  # the inverted value
b**2  # the squared value
# Comparison between arrays of the same size yield Boolean arrays
ar2=np.array([[1,5,-7],[9,8,12]])
ar1<ar2
# The slicing of one-dimensional arrays is similar to the slicing of lists
arr=np.arange(7,20)
# Indexing an element of the array
arr[0]
# Slicing the elements from the array 
arr[2:7]  # Including first but excluding the last element 
# Assigning the arrays value to a different value
arr[1:4]=12
arr  # The array elements from the second to the 4th are assigned to 12
# To note is that the slices in Numpy data are views on the original array; hence any changes within the slice would affect the original array as well
sl=arr[1:4]
sl[0]=12345
arr  # 12345 is in the original array 
# [:] the bar slice can be used to assign all values of an array 
sl[:]=0
arr  #assigning all values in the slice to 0 changes the original array
# With arrays of higher dimensions the elements at each index are arrays themselves
arr2d=np.array([[1,4,5],[-1,8,19],[5,7,9]])
# The elements at each index are not scalars but rather 1D arrays
# Retrieving the second row of an array 
arr2d[1]
# The second element of the first array 
arr2d[0][1]
# An alternative way would be using comma separation to select an element 
arr2d[0,1]
# Axis0=> the first element is a row; Axis1=> the second element is a column
arr3d=np.array([[[1,2,3],[9,17,-8]],[[9,16,-3],[5,9,11]]])
arr3d  # the 2*2*3 array 
# While indexing we are going to get lower level arrays
arr3d[0]  # Obtaining a first 3*2 array 
# Both scalar values and arrays can be assigned to the sliced arrays
# Two comma separated indices can be used on the multidimensional arrays
arr3d[0,1]
# Indexing can be also done in two steps
x=arr3d[0]  # The first index
y=x[1]  # The second index
# Comma indexing would not work with the built-in Python objects such as lists of lists
# 1D arrays can be sliced used Python list syntax
a=np.array([1,7,-9,8,4,12,-1,0,9,8,7,6,5])
a[1:4] # Slicing from the second to the forth element 
# While slicing the 2D array 
arr2d=np.array([[1,3,16],[2,-5,15],[20,1,13]])
lower=arr2d[:2,1]  # the first slice done along the rows the second slice is done along the columns
# Determining the shape of an array 
lower.shape
# Selecting third column and first two rows
arr2d[:2,2]
# Colon means selecting an entire axis like so
arr2d[:,:1]  # Selecting all rows and the first column
# Again we can assign a value to a whole slice section 
arr2d[:,:2]=12
arr2d  # The source array is changed as well 
# Boolean indexing of NumPy arrays
l1=['Ali','Axel','Jackob','Tamara','Janush']
# Creating a list of random elements
random_list=random.choices(l1,k=8)
names=np.array(random_list,dtype='U4') # Creating a NumPy array from these values 
# The 2D data very each row corrresponds to a name
data = np.array([[4, 7], [0, 2], [-5, 6], [0, 0], [1, 2],[-12, -4], [3, 4],[8,-9]])
data
# Comparisons with NumPy arrays are also vectorized
names=="Axel"  # A Boolean array is returned
# This Boolean array can be further used for filtering the data
data[names=="Axel"]  # The data corresponding to Axel 
# Boolean indexing can be mixed with the row,column indexing as well
data[names=="Axel",1]  # Selecting rows corresponding to the name Axel and the second column

# We can also negate a condition on names
names!="Axel"
data[names!="Axel"]  # Selecting the data while the name was negated
# Alternative way of inverting the condition using ~
~(names=="Axel")
data[~(names=="Axel")]  # Also selects the data corresponding to a name different from Axel
# The Boolean conditions can be assigned to a variable and this variable can be then negated
cond=names=="Axel"
data[~cond]
# Boolean operators & (and) as well as | (or) can be used to combine multiple Boolean conditions
mask= (names=="Axel")|(names=="Ali")  # Creating a Boolean array with or 
data[mask]
# The data can be set to certain value if the Boolean indexing returns True
data[names!="Axel"]=0
# Or the other comparison would be
data[data>0]=1 
data  # All values larger than 0 were set to 1

# Fancy indexing
arra=np.zeros((8,4), dtype="int64")  # rows,columns
for i in range(8):
    arra[i]=i
# To select a subset of rows one can pass the integers in the desired order
arra[[3,4,5]]  # Using list to select the desired rows 
# Negative indices would return rows from the other end
arra[[-2,-3,-1]] # Using lists in order to index the rows;the order of rows remains as in original data

# Random array 
arr2=np.arange(32).reshape(8,4) # The array of 8 rows and 4 columns
# Using lists to select elements for a specific and column 
arr2[[1,2,5,0],[0,2,3,3]]  # Selecting in a way that corresponds to each tuple of indices 
# It is essential to keep in mind that fancy indexing always copies the elements into a new array 
arr2[[1,2,3,-2],[0,1,3,-1]]=12

# Transposing method on the arrays
ara=np.arange(18).reshape((6,3)) # Returning a value with 6 rows and 3 columns
# Transposing the array
ara.T
# Transposing is often conducted for computing the inner dot product of a matrix
np.dot(ara.T,ara)
# An alternative to np.dot is the @ operator; the other way of matrix multiplication 
ara.T@ara  

# Pseudorandom number generation 
# np.random has methods to create random numbers for a variety of distributions
# Example: standart normal distribution 
np.random.standard_normal(size=(4,4)) # The tuple indicates the matrix's form 
# There is a built-in alternative in random normalvariate
from random import normalvariate
N=1000000
timeit.timeit(stmt="[normalvariate(0,1) for i in range(N)]",setup="from random import normalvariate;N=100")
# Now we can do the same operation in Numpy
timeit.timeit(stmt="np.random.standard_normal(size=(20,5))",setup="import numpy as np")
# 59.2 vs 2.5 seconds
# A custom generator can be created if don't want to use the default one
rng=np.random.default_rng(seed=100)
data=rng.standard_normal(size=(2,3))
data  # creating a values from standart normal distribution 
type(rng)  # A random number generator

# Univeral functions (ufunc) produce elementwise operations on the arrays
# Vectorized wrappers for simple functions
a1=np.array([[1,2,4],[9,8,3],[6,15,3]])
# Eelemntwise transformations
np.sqrt(a1) # square root
np.exp(a1) # exponential function 
# Binary ufunctions are taking values from 2 arrays: sum,min,max
x=rng.normal(size=(2,3),loc=2,scale=0.5)
y=rng.normal(size=(2,3),loc=2,scale=0.5)
# The maximum values for two arrays
m=np.maximum(x,y)
m
# Some binary functions may return more than 1 output 
# np.modf returns integral and fractional parts of the numpy float number
a1=np.random.normal(size=(3,3),loc=5,scale=1)
np.modf(a1)  # returns two outputs: floating part and integer part
# Creating an array of random numbers
a2=np.random.standard_normal(7)*10
a2  # An array resulting from multiplication of the standard_normal() array *5

# Some ufuncts have out argument that allows to assign the value to the same array 
out=np.zeros(shape=(3,3))
np.add(out,1) # the source array did not change
np.add(out,1,out=out) # adding 1 to the array inplace

# Meshgrid function can be used for creating a rectangular grid
point=np.arange(-5,5,0.01)  # Creating 100 points 
xs,ys=np.meshgrid(point,point)  # Creating a grid from the points

# Evaluating the function=> radius of a circle
z=np.sqrt(xs**2+ys**2)  # the circle 
# Creating an image of the circle
plt.imshow(z,cmap=plt.cm.gray,extent=[-5,5,-5,5])
plt.colorbar()
plt.title("Image plot of $\sqrt{x^2+y^2}$ for a grid of values")

# np.where is an alternative of x if condition else y
xarr = np.array([1.1, 1.2, 1.3, 1.4, 1.5])
yarr=np.add(xarr,1)  # adding 1 to each element of an array
cond = np.array([True, False, True, True, False])

# Solution using list comprehension 
res=[(x if c else y) for x,y,c in zip(xarr,yarr,cond)]

# An alternative way is implementation of np.where
r=np.where(cond,xarr,yarr) # much faster

# Creating a matrix of standard normal distribution numbers
matrix=np.random.standard_normal(size=(4,4))
# Matrix of Boolean values
con=matrix>0
# Replacing al negative values with -2; all positive values with 2
np.where(con,2,-2)   # condition is true x else y
# The array and scalar values can be combined in np.where
np.where(con,2,matrix)  

# Creating an array and some aggregate statistics
arr=np.random.standard_normal(size=(3,3))
# Computing the mean of an array
arr.mean()
np.mean(array)
# The sum in the array
arr.sum()
# The axis parameter specified in the aggrageate functions enables computing statistics rowwise or columnwise
arr.mean(axis=0)  # The mean value in each row
arr.std(axis=1)  # The standard deviation in each column 

# cumsum() and cumprod() produce an array of intermediate results
arr=np.array([1,-5,16,7,8,19,0,-3])
arr.cumsum()  # Each element is the sum of 2 previous elements 
arr.cumprod() # Each element is the product of 2 previous elements 
# Both functions can function if a specific axis is specified
a=np.array([[1,6,17],[9,-8,7],[14,31,-7]])
a.cumsum(axis=0)  # the cumulative sum along the rows
a.cumprod(axis=1) # the cumulative product along the columns 

# Methods in the Boolean arrays
a_1=np.random.standard_normal(100)
a_1
# Using Boolean arrays for summing up only positive or negative values
(a_1>0).sum() # Number of positive values
(a_1<0).sum() # Number of negative values
# The True value is associated with 1, the False value is associated with 0 output
# Two additional methods any() and all() can be used on Numpy arrays
# any() returns True if any elements in the array are True
# all() returns True if all elements in the array are True
bool=np.array([True,False,True,True,False])
bool.any()  # True
bool.all()  # Falses

# Sorting of NumPy arrays
# Like lists NumPy arrays can sorted using sort() method
arr=np.random.standard_normal(6)
arr.sort()
arr # the ascending sorting of the 1D NumPy array
# For multidimensional array sorting can be conducted along both rows and column axis
a1=np.array([[1,5,17],[-5,9,17],[6,18,2]])
# Sorting along the rows
a1.sort(axis=0)  # ascending sorting
# Sorting along the columns
a1.sort(axis=1)  # ascending sorting 
# While the NumPy method sort() sorts the array inplace
# The high order np.sort() returns a sorted copy of an array 
ar1=np.array([1,6,17,8,-9,15,64,5,8,-7])
ar2=np.sort(ar1)  # returning the sorted values of an array 
ar2 

# np.unique() can be used to select the unique values from an array 
names = np.array(["Bob", "Will", "Joe", "Bob", "Will", "Joe", "Joe"])
np.unique(names)  # Returnining the unique elements of the list 
# The pure Python code for that would be:
sorted(set(names))  # Creating a set then sorting it 

# numpy.in1d tests the memebership of one array to the other
int1=np.array([1,4,5,6,7,19,7,8,90,86,53])
int2=np.arange(9)
np.in1d(int1,int2)  # Returns a Boolean array showing whether a value from the first array is present in the second

# Saving the NumPy data
arr=np.arange(10)
arr.reshape(5,2) # Reshaping an array of 5 rows with 2 elements in each 
# Saving the NumPy data in npy format
np.save("some_arr",arr)
# The file can be further loaded with np.load function 
np.load("some_arr.npy")  # Loading the NumPy array 
# Multiple arrays can be saved together using numpy.savez function 
a=np.random.standard_normal(size=(4,3))
b=np.arange(50)
np.savez("array_archive",a=a,b=b)  # We get the .npz file
# While loading it we get a dictionary like object that loads the data lazily 
arch=np.load("array_archive.npz")  
arch["b"]  # each element is going to be saved as a dictionary object 
# An alternative is compressing the data using numpy.savez_compressed
np.savez_compressed("compressed_data",a=arr,b=arr)

# To calculate the dot product of two matrices we get 
x=np.arange(12)
x.reshape(4,3)
y=np.arange(12)
y.reshape(4,3)
# There 2 ways to calculate the matrix products of 2 matrices
r=np.dot(x,y)
# An alternative would be using the dot method of the matrix
x.dot(y)
# It is also possible to multiply two arrays using @ operator 
ar=np.array([[1,2,3],[4,5,6]])
ar@np.ones(3)  # multiplication returns a one-dimensional array 

# np.linalg has a set of standart matrix decomposition and things like determinant and inverse matrix
from numpy.linalg import inv,qr
X=np.random.standard_normal(size=(4,4))
Y=np.random.standard_normal(size=(4,4))
prod=X.T@Y # Multiplication product of 2 matices
# Computing an inverse matrix of a given matrix
inv(prod) # Computing an inverted matrix
# Multiplyng a matrix and inverted matrix
prod@inv(prod)

# Appplication of NumPy random walks 
# Starting from 0 with steps of -1,1 at equal probability 
import random 
position=0
walk=[position]
nsteps=1000
for _ in range(nsteps):
    step=1 if random.randint(0,1) else -1  # 1 is equivalent to True 
    position+=step
    walk.append(position)
plt.plot(walk[:100])
plt.xticks(ticks=range(0,105,5))
# Walk is actually a cumulative sum o random steps and could be evaluated as an array expression 
nsteps=1000
pos=np.random.randint(0,2,size=nsteps)
# If having 0 we get 0 we replace it with -1
steps=np.where(pos==0,-1,1)  
# The walks are the cumulative sum of the steps
walk=steps.cumsum()
# We can thus get the minimum and the maximum value of the steps
walk.min()  # -39
walk.max()  # 22   the minimal and maximal values
# Determining how long it took for the random.walk to go for 10 steps in either direction 
(np.abs(walk)>=10).argmax()  # Returning the index of first maximum
# Simulating many random walks 
# Simulating 5000 random walks with 1000 steps each 
nwalks=5000
nsteps=1000
draws=np.random.randint(0,2,size=(nwalks,nsteps))  # 0 or 1
steps=np.where(draws>0,-1,1)
# Calculatig the sum per row corresponding to each random walk 
walks=steps.cumsum(axis=1)  # the cumulative sum per row 
# Determining the maximum value
walks.max()
# Determining the minimal value
walks.min()
# The minimal crossing time to 30 or -30 
hits30=(np.abs(walks)>=30).any(axis=1)  # Finding the rows where random walk crosses 30
hits30
# number of steps that hit -30 or 30
hits30.sum()  # 3394
# Finding the crossing times of an array 
crossing_times=(np.abs(walks[hits30]>=30)).argmax(axis=1)  
# Filtering out the rows which cross 30; finding the indices of the first crossing 
crossing_times
# We can compute the average crossing times
crossing_times.mean()
