#Demostrate how variables are created and how they work
#Author:Jesse lin
#Date: 6th May 2026
#Version 1.1
#TODO
#   Store a string
#   Store different types of numbers
#   Assign the value of one variable to another
#   Do calculations with variables and store results

'''#Store a String
greeting = "Hello World"
print(greeting)
random_variable = "67"#Storing a number as text
print(random_variable)

#Stores different types of numbers
#Storing an integer (whole number)
num_1 = 7
print(f"The variable called num_1 which contains {num_1} is a {type(num_1)}")

#Stores a float number
num_2 = 9.5
print(f"The variable called num_2 which contains {num_2} is a {type(num_2)}")

##assign the value of one variable to another
num_2 = greeting
print(f"num_2 has the value of {greeting}")
print(f"num_2 has now become a {type(num_2)}")'''

# Do calculations with variables and store the results
num_1 = 5
num_2 = 18
sum = num_1 + num_2
print(sum)

#Add up strings this is called concatenation
sum_string1 = "18"
sum_string2 = "5"

sum_string_total = sum_string1 + sum_string2
print(sum_string_total)
#total prints as 185. This is not a number
#This is text

#Print Formatting
#f stands for 'format'.
#Insert the value of the variable into the strings 
#Using curly brackets
print(f"My calculation for adding {num_1} and {num_2} together is {sum}.")

#Old way of formatting strings
print("My calculation for concatenating {} and {} is {}".format(sum_string1, sum_string2, sum_string_total))

#Greet someone
#3 types of print formatting
name = "Jesse"
print("Kia ora, my name is",name)
print("Kia ora, my name is {}.".format(name))
print(f"Kia ora, my name is {name}.")
