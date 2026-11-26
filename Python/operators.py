#expresion -> combination of operator and operand
# operator -> symbols (+,-, in, and, etc) used to perform specific mathematical operations
# operand -> 


# 1. Arthemetic operators
# a. additon -> +
# b. subtraction -> -
# c. division -> / -> always gives float value as output tho the result of division is an int
# d. multipllication -> *  -> 
# e. modulus -> % -> remainder
# f. floor division -> floor value is the nearest smallest value (1.4 -> 1 <------> 1.6 -> 2, 1.5 -> left side so -2)
# g. to the power -> **

# remember that float + int is float
# for string concatination -> + between only string not int 

#you cant subtract two strings ->  str - str

# you can multiply a string with num (str * int) not string multiple string (str * str  is no no)

a = 10
b = 98.2
str1 = "JungKook"
str2 = "Jeon"
print(a + b)
print(str1 * 2)
print(str1 + str2)

# 2. Compatison operator
# a. == (true if equl)
# b. != (true if not equal)
# c. <= (true if less than or equal to)
# d. >= (true if greater than or equal to)

print(a == b)
print(a <= b)

# 3. Assignment operators
# a. =
# b. -=  (a = a - b -> a -= b)
# c. += 
# d. /= 
# e. *= 


a = 8
b = 6
a -= b
a = 8
a = a - b

# 4. Logical and operator
# a. and
# b. or
# c. not


# 5. Special operator
# a. in  (sensitive R != r)
# b. is  (both are at same memory location or not)
