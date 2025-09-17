
print("Hello, Sai Kiran")  # output :- Hello, Sai Kiran

# VARIABLES EXAMPLES WITH COMMENTS:- 
name = "Sai Kiran"   # A string variable      
age = 23             # An integer variable   
height = 5.9         # A float variable       
print(name)          # output:- Sai Kiran
print(age)           # output:- 23
print(height)        # output :- 5.9

# DATA TYPES EXAMPLES WITH COMMENTS :-

name = "Sai Kiran"       # str
age = 23                 # int
height = 5.9             # float
is_student = True        # bool

print(type(name))         #output:- # <class 'str'>
print(type(age))          #output:- # <class 'int'>
print(type(height))       #output:- # <class 'float'>
print(type(is_student))   #output:- # <class 'bool'>

# TYPE CONVERSION EXAMPLES WITH COMMENTS :-

# string ----> integer
age = input("Enter your age: ")  # string                           #eg:- age 23
print(type(age))                 # <class 'str'>                  #output:- <class 'str'>
age = int(age)                   # Convert string to integer
print(age + 5)                   # Works now                      #output:- 28

#Integer ----> String Conversion
age = 25                           #integer
age_str = str(age)                 #converting to string
print(type(age_str))               #output <class 'str'>
print("Your age is " + age_str)    #output Your age is 25

#Float ----> Integer
price = 99.99          # float
price_int = int(price) # converting to integer
print(price_int)       # Output: 99  # Decimal part (.99) is just cut off, not rounded

# integer ----> float
age = 25                 # Integer
age_float = float(age)   # Convert to float
print(age_float)         # Output: 25.0
print(type(age_float))   # <class 'float'>

#string ----> float 
num_str = "3.14"               #string
num_float = float(num_str)     #converting to float
print(num_float)               # Output: 3.14
print(type(num_float))         # <class 'float'>

#float ----> string 
pi = 3.14159              #float
pi_str = str(pi)          #converting to string
print(pi_str)             # Output: '3.14159' (as string)
print(type(pi_str))         # <class 'str'>



#INPUT CREATION:-

name = input("Enter your name: ")             # Take input from the user for their name
age = input("Enter your age: ")               # Take input from the user for their age
print("Hello, " + name + " ")                 # Print a greeting message including the user's name
print("You are " + age + " years old.")       # Print the age of the user as part of a message

#output #Enter your name: Sai Kiran
#output #Enter your age:23
# Hello, sai kiran 
# You are 23 years old.