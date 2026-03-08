# Importing the necessesary modules
import random 
# Defining a function which proves if an element is iterable
def is_iterable(obj):
    try:
        iter(obj)
        return True 
    except TypeError:
        return False
# Testing this function 
is_iterable([1,2,3,4])  # Lists are iterable 
is_iterable("name")  # Strings are iterable
is_iterable(7)  # Integers are not iterable
# Formatting method on strings
template="{0:.2f} {1:s} are worth US${2:d}"  
# .2f shows a float point; s is a string d is an integer value
# To substitute this arguments we pass the list of substituents in the format method
template.format(1.5,"manats",1)
# An alternative to the format method are the f-strings
amount=10
currency="peso"
dollars=1
res=f"{amount} {currency} is equal to {dollars} US dollars"
print(res)
# Format specifiers can be added to each expression to specify how the string is formatted
amount=200
currency="rubles"
rate=1.3
res=f"{amount} {currency} is worth {amount/rate: .2f} manats"  # specifying 2 digits after comma
print(res)
# Using the Unicode encoding we could convert all charaters from a string 
string="espanol"
# The UTF-8 representation can be obtaied using the encode method
uni=string.encode("utf-8")
type(uni)  # the bytes type of encoding 
# The reverse operation of encode is decoding
v=uni.decode("utf-8")
print(v)  # The string value is returned
# None can be used as a default value for Python functions
def add_and_multiply(a,b,c=None):
    res=a+b
    if c is not None:
        res=res*c
    return res  
add_and_multiply(10,4,3) 

# Importing the datetime function from datetime modul
from datetime import datetime,date,time
t=datetime(2011,10,29,20,30,21)  # The built-in datetime modul's functionality 
# Obtaing the day from the datetime
t.day
# Obtaining the minute value from the datetime
t.minute
# The date and time can be extracted by callling methods on the datetime 
d=t.date()
print(d)
# Retrieving the time
tim=t.time()
print(tim)  # Retrieving the date and the time respectively 
# The continue keyword can be used to keep for looping till a condition is not True
sequence = [1, 2, None, 4, None, 5]
total=0
for val in sequence:
    if val is None:
        continue
    else:
        total+=val
# Summing up the values until 5
sequence = [1, 2, 0, 4, 6, 5, 2, 1]
val_until_5=0
for val in sequence:
    if val==5:
        break
    else:
        val_until_5+=val
print(val_until_5)  # The sum of values until  is reached
# The break keyword only terminates the inner loop the outer loops will continue to proceed
for i in range(4):
    for j in range(4):
        if j>i:
            break 
        print((i,j))  # Printing the corresponding tuples
# pass is used to denote to do nothing 
def pos_neg(x):
    if x>0:
        print("The value is positive")
    elif x==0:
        pass
    else:
        print("The value is negative")
pos_neg(-6)

    
# Tuples are immutable objects; meaning that the value assignment is not possible in their case
tu1=([1,2],True,"name")
# Yet if an object inside a tuple is mutable such as list one can access it inplace
tu1[0].append(3)
# Tuples can be concatenated using + operator
tu1=(1,[4,"name"],True)
tu2=("love",)
res=tu1+tu2 
# Also tuples can be proloned by multiplication 
res*4
# Unpacking tuples
a,b=1,3  # Element assignment can be done in this way 
# Iterating over a sequence of tuples or lists
seq=((1,2,3),(4,5,6),(7,8,9))
for a,b,c in seq:
    print(f"a:{a} b:{b} c:{c}")
# We can use *res keyword to capture the later part of a tuple 
a,b,*_=(4,5,6,7,11,20,-1,90,13)
a  # the rest of the tuple
# As tuple are immutable there are not may instance method associated with them: one is count()
tu1=random.choices([1,2,7,3],k=20)
tu1=tuple(tu1)
tu1.count(1)  # 4 element 1 in the tuple

# List elements
# Lists are mutable meaning that their content can be modified
# Lists can be created using the [] square brackets or list() function 
tup=("foo","bar","bar")
# A list from the tuple
l=list(tup)
# The elements in the list can be assigned to the new values
l[1]="name"
# Lists are mutable meaning that their elements can be modified in place
# Creating a generator
gen=range(10)
li=list(gen)
print(li)  # Numbers from 0 to 9
# Elements can be added to the list end with the append method
li.append("numbers")
# Using insert you can insert element at a specific location in the list 
li.insert(0,3)  # inserting elemnet at a specific position: number,element

# Pop which removes element of a particular index
li.pop(2) # returned third element: 1
# Elements can be removed from the list using remove method; whereby the instance of an element should be used
li.remove(2)
# in keyword can be used to check if the list contains a certain value
4 in li # result is True
# not keyword can be used to negate it
4 not in li  # result is False
# Two lists can be concatenated using + sign 
li+[9,5,6]
# extend method can be used to append multiple values to a list 
li.extend([2,9,"name"])
# extending lists is usually significantly faster than concatenating them using +
# sort() function can be used to sort a list in place
a = [7, 2, 5, 1, 3]
a.sort()
print(a)  # sorting values in the ascending order
# the key function in the sort methods enables sorting based on the certain key
words=["apple","name","fear","future"]
words.sort(key=len)
print(words)  # sorting words length in the ascending order
# slicing can be used to select a portion of a list 
li=list(range(20)) 
random.shuffle(li)  # shuffling the list's elements
# taking a slice of a list 
li[1:4]  # from the 2nd to the 4th element
# start including; stop excluding; the number of elements stop-start
# the slice can be assigned to the sequence of elements
li[3:6]=19,80,79
print(li)  # only the element sequence must be chosen 
# if the start or stop positions are omitted they result in the start of the sequnce or end of the sequence
li[:4]
li[1:] 
# The step can be specified after the second colon (e.g for reversing a list or selecting every second element)
li[::-1] # reverting a list
li[::2] # selecting every second element 

# Dictionary=> collection of keys:values assigned to each other
# An example of a dictionary
d1 = {"a": "some value", "b": [1, 2, 3, 4]}
# Element assignment to a key 
d1[7]="number"
# Accessing an element of a dictionary 
d1["a"]
# Using the in operator we can check if the dictionary contains the specified key 
"b" in d1
# The deleting from a dictionary can be done using the del keyword with index passed and the pop method
del d1[7]  # deleting the dictionary's element 
d1.pop("a")  # 'some value' the result is returned
# keys() and values() methods gives iterators of keys and values respectively; the order of keys and values depends on their insertion into a dictionary 
d={}
for i,el1 in enumerate(list(range(20))):
    for j,el2 in enumerate(list(range(20))):
        el2=str(el2)
        if i==j:
            d[el2]=el1 
# The keys of a dictionary 
list(d.keys())
# The values in a dictionary 
list(d.values())
# The items() method can be used to iterate over the tuples of (key,val)
list(d.items())
# Using update method one dictionary can be merged into the other
d.update({"name":"Aziz","age":"21"})
# if the dictionary containined keys passed with update the old dictionary values corresponding to this keys will be discarded
# Zipping is a convenient way to create dictionaries from sequences
seq1=list(range(20))
seq2=[str(x) for x in list(range(20))]
mapping={}
for v1,v2 in zip(seq1,seq2):
    mapping[v2]=v1
# get(key,default_value) can be applied to obtain a default_value if key is absent 
d.get('90',0) # returning 0 as key not present 
# setdefault method returns a value for key if it exists; if no it sets a default value for a key and returns it
words = ["apple", "bat", "bar", "atom", "book"]
by_letter={}  # we want to assign the keys as letters and words starting from this letters as values
for word in words:
    letter=word[0]
    by_letter.setdefault(letter,[]).append(word)
    # returning an empty list if the key does not exist; appending the word to the list
# The built-in collections have defaultdict class which enables specifying which object to return if the key does not exist 
from collections import defaultdict
d_1=defaultdict(list)
for word in words:
    letter=word[0]  # the word's first letter is going to be used as a key 
    d_1[letter].append(word)

# In order to be a dictionary key the object has to be immutable==hashable as string,integer or tuple
# The hashability of an object can be proved with hash function 
hash("string")
# unhaschable objects lead to the TypeError when passed to the hash function 
# such as lists an inhashable object type
# to use lists as dictionary keys they could be converted into tuples
lis=[1,2,3]
by_letter[tuple(lis)]="infinity"
# Set is unordered collection of unique elements
# sets can be created with curly brackets {} or set function 
se=set([1,1,1,2,3,3])
print(se)  # {1,2,3} each element is present uniquelly

# The set of two sets: set of elements ocurring in either set 
a={1,2,3,4}
b={4,5,6}
a.union(b)  # taking U of both sets
# an alternative to this method is the binary operator |
a|b  # taking union of the sets
# in order to find elements occuring in both sets intersection method and & operator can be used
a.intersection(b)
a&b  # returns 4 present in both sets
# To check if a list is a subset of the other list
s_1={1,2,3,4,5,6}
{1,2,3}.issubset(s_1)  # True is returned 
# Sets are equal if and only if thir contents are equal 
{1,2,3}=={3,2,1} # True is returned 
# built-in sequence functions
# 1. enumerate: while iterating keeping track of the current item 
lis=random.choices([1,2,3],k=9)
for ind,el in enumerate(lis):
    print(ind*el)
# 2. sorted function sorts the elements of a list; key can be specified to sort the elements in a specific way 
sorted(lis)  # sorting the list's elements
# 3. zip() function creates s a list of tuples; pairing up iterable's elements
seq1=["a","b","c"]
seq2=[1,2,3]
z=zip(seq1,seq2)
list(z)  # creates a list of tuples 
# The number of elements it produces is determined by the shortest sequence
# 4. reversed iterates over the elements in the reverse order
list(reversed(range(10)))  

# List comprehension 
# [exp for value in collection if condition]
strings = ["a", "as", "bat", "car", "dove", "python"]
x=[val.upper() for val in strings if len(val)>2]
print(x) # 'bar','cat','dove','python'
# Dictionary comprehension=>{key.exp:val.exp for value in collection if condition}
# Set comprehension=>{val for val in set if condition}
# Set comprehension can be used for instance to calculate the unique length of strings
uni_len={len(val) for val in strings}
print(uni_len)
# An alternative would be to use the map function 
set(map(len,strings)) 
# Creating a look-up map for values and their location in the string 
look_up={index:val for index,val in enumerate(strings)}

# Selecting names having more than 2 as in them 
all_data = [["John", "Emily", "Michael", "Mary", "Steven"],["Maria", "Juan", "Javier", "Natalia", "Pilar"]]
enough_as=[]
for name in all_data:
    l=[x for x in name if x.count("a")>=2]
    enough_as.extend(l)
# for the nested loops the inner loop is written first 
result=[name for names in all_data for name in names if name.count("a")>=2]

# flattening a list of tuples 
some_tuples = [(1, 2, 3), (4, 5, 6), (7, 8, 9)]
li=[x for tuple in some_tuples for x in tuple]

# Functions in Python; declared by the def keyword with optional return keyword
# Each function has positional and keyword arguments=> used to specify a default value of an argument; the specification of keyword arguments is thus only optional 
def my_funct2(x,y,z=1.5):
    if z>1:
        return z*(x+y)
    else:
        return z/(x+y)
# Local namespace=> created inside the function and destroyed after its termination 
a=[]
def func():
    for i in range(5):
        a.append(i)
# After we create a variable in the global namespace the values will be appended with each iteration 
import re
states = [" #Alabama ", "Georgia!", "Georgia?", "georgia#", "FlOrIda?","south carolina##", "West virginia?"]
def clean_strings(strings):
    result=[]
    for value in strings:
        value=value.strip()
        value=re.sub("[?!#]","",value)
        value=value.title()
        result.append(value)
    return result
# cleaning the states names
clean_strings(states)
# the built-in map function applies the function to a sequence of some kind
def remove_punctuation(val):
    return re.sub("[!#?]","",val)

for x in map(remove_punctuation,states):
    print(x)  

# Anonymous/Lambda functions
# Lambda functions:: functions consisting of a single statement; the result of which is a return value
strings = ["foo", "card", "bar", "aaaa", "abab"]
# Finding words by the number of distinct letters
sorted(strings,key=lambda x:len(set(x)))  
# the "aaaa" is in the first position consisting only of one type of letters
# an iterator is an object which yields for Python interpreter when used in the context of for loop
# generators can return a sequence of multiple values by pausing and resuming execution each time a generator is used
# to create a generator use yield instead of return keyword inside the function 
def squares(n=10):
    print(f"Gnerating values from 1 to {n**2}")
    for i in range(1,n+1):
        yield i**2
gen=squares()  # no code is produced
for x in gen:
    print(x, end=" ")
# if enclosing an expresion in the paretheses instead of brackets=> generator will be obtained
gen=(x**2 for x in range(10))
for i in gen:
    print(i)  # retrieving elements from a generator
# Genrators can be used instead of list compehensions
sum(x**2 for x in range(100))  # using generator as input for the sum function 
dict((i,i**2) for i in range(5)) # creating a dictionary of i,i**2
# the first input is key; the second is a value
# generator versions can be significantly faster

# The itertools library has has collections of many generators
import itertools
def first_letter(word):
    letter=word[0]  # returning a first letter of the word
    return letter
# The list of names 
names = ["Alan", "Adam", "Wes", "Will", "Albert", "Steven"]
for letter,name in itertools.groupby(names,first_letter):
    print(letter,list(name))

# To handle exceptions in Python the try/except blocks can be used
def attempt_float(x):
    try:
        return float(x)
    except:
        return x
attempt_float("something") # returning the input
# To supress the errors of a certain type this type can be specified after except
def attempt_float(x):
    try:
        return float(x)
    except (ValueError,TypeError):
        return x
# To catch multiple errors we can state the error typesin paretethes
# finally keyword might be used regardless if the previous code succeeds

# Files and operating systems
# File opening can be done with the open function with absolute or relative paths
path=r"C:\Users\User\Downloads\1My_name_is_Aziz.txt"
# The absolute path to the file
f=open(path,encoding="utf-8",mode="r")  # opening this file
# "utf-8" encoding specified because the default Unicode encoding varies between the files
# by default each file is opened in the reading mode 
f.close() 
# One could iterate through the lines of a file 
for l in f:
    print(l)  # Printing the lines in the file 
# to remove the EOL (end of line elements) from the lines of a file
lines=[l.rstrip() for l in open(path,encoding="utf-8",mode='r')]   
# it is recommended to close the files after the end of work 
f.close()

# one alternative may be using with statements:: this will automatically close the file when exiting the with block 
with open(path,encoding="utf-8") as f:
    line=[l.rstrip() for l in f]
print(line) 
# File modes can specified in the open function 
# Examples:'a' for appending, 'w' for writing, rewriting if the file already exists; 'x' writing the file if the path doesn't exist,'r' for reading a file
# Methods for read,seak and tell can be used on the file objects

with open(path,encoding="utf-8") as f:
    print(f.read(19))  # printing the first 19 characters of a file
    print(f.tell())  # 20 bytes were used to decode 19 characters

# checking the system's default encoding 
import sys
sys.getdefaultencoding() # 'utf-8' the default encoding of the system 
# when opening files it is better to specify the default encoding such as encoding='utf-8'

# The seek method changes the position of a byte in the file
f=open(path,encoding='utf-8')
f.seek(6)
# starting from the sixth position of the file 
f.read(10)
f.tell() # 16 the position in the file
f.close() # closing the file

# write() and writelines() method can be used to write text in the files 
path=r"C:\Users\User\Downloads\1My_name_is_Aziz.txt" 
with open(path,mode="r") as f:
    lines=f.readlines() 
print(lines) # Storing the documnet lines as list 

# Looking at the strings with the length larger than one
with open(path,mode='r') as f:
    for l in f:
        if len(l)>2:
            print(l)

# If we have non Latin characters in the file there might be a difference between reading the file in binary and normal mode
path2=r"C:\Users\User\Downloads\AzMyname.txt"
with open(path2,mode='r') as f:
    for l in f.readlines():
        print(l) 

# If using the read method in the normal mode then enough bytes will be read to get these characters
with open(path2,mode='r') as f:
    print(f.read(20))  # printing first 20 characters in the file 

# In cotrast if the file is opened in the binary mode read method requests the exact number of bytes
with open(path2,mode='rb') as f:
    d=f.read(20)
# The data determines the number of strings specified 
# The bytes representation can be decoded but only if each Unicode character is fully formed
d.decode('utf-8')
# If while using the seek method the bytes fall in the middle of an Unicode character then subsequent reading would return an error
f=open(path2,mode='r')
f.seek(5) # replacing the byte parameter to a certain position 
f.read(20)  # returns an error since the Unicode character is not fully formed
