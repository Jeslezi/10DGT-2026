
# Demonstrate how to use an IF statement
# Author Jesse Lin
#1 May 2026
# Version 1

'''TODO create a program that will ask the user whether
they like coffee or not. If they do not like coffee
I will try to persuade them to try it'''

#Coffee program
# Checking if you like coffee
'''keep_going = ""
while keep_going == "":
    like_coffee = input("Do you like coffee?")
    #print(like_coffee)
    if like_coffee == "yes":
        print("That is great! I like coffee too")
        keep_going = "no"
    elif like_coffee == "no":
        print("You are missing out, why not give it a try")
        keep_going = input("Press <enter> to continue or any other key")
    else:
        print("Try again")'''
        
num_1 = int(input("Please enter your first number: "))
num_2 = int(input("Please enter your second number: "))

sum = num_1 + num_2

print(f"the answer to both your numbers added together is {sum}")
