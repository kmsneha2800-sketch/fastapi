
# # print("sneha")

# # # string


# # # set
# # t1 = ("a",6,2,3,7,3,2,6,4,8,9,0,8,1,2,6,"aaa",'test',63.3,63.4)
# # print(t1)

# # # List

# # # extend and insert


# # # dict
# # d1 = {'name':'Sneha', 'age':26}
# # print(d1)


# # # operators:
# # arithmentic ----- +,-,*,/, //, %
# # assigment ------ +=,-=,*=, /=, %=,=
# # relational/comparision ----- ==, <,>, <=, >=
# # logical ----- and, or, not
# # bitwise ------ bitwise left <<, bitwise right >>
# # special Membership ------- in, not in
# # identity ----- is, is not


''' from Udemy course -  Learn Python Programming for fastapi '''
# # # variables - it is a container to store data values. In python, variables are created when you assign a value to it.
# # cost = 100000
# # tax_percent = .2
# # tax = cost * tax_percent    
# # print(tax)

# # username = 'kmsneha2800-sketch'
# # first_name = 'Sneha'
# # print(username)
# # print(first_name)

# # ''' assignment
# # Write a Python program that can do the following:
# # 1. You have $50
# # 2. You buy an item that is $15, that has a 3% tax
# # 3. Using the print()  Print how much money you have left, after purchasing the item.
# # '''
# # money = 50
# # item_price = 15
# # tax = 0.03 # 3% tax
# # item_tax = item_price * tax
# # money_left = money - item_price - item_tax
# # print(money_left)

# # # String - a sequence of characters. It is a data type in python. Strings are surrounded by either single quotation marks, or double quotation marks.
# # a = 'hi'
# # b = "sneha"
# # print(a,b)
# # # format string
# # first_name = "Hema"
# # last_name = "Latha"
# # print(f"Hi {first_name}")
# # sentance = "hi {}"
# # print(sentance.format(last_name))

# # ##user input - a way to get input from the user. The input() function allows user input.

# # your_name = input("Enter your name: " )
# # days = input("how many days before your birthday: ")
# # print(f"Hi {your_name} only {days} days before your birthday!")

# '''
# String Assignment
# String Assignment. (This can be tricky so feel free to watch solution so we can do it together)
# 1. Ask the user how many days until their birthday
# 2. Using the print()function. Print an approx. number of weeks until their birthday
# 3. 1 week is = to 7 days
# '''
# user_birthday = int(input("How many days until their birthday: "))
# print(round(user_birthday/7))



# # list - a collection which is ordered and changeable. Allows duplicate members.
# my_list = [1,2,3]
# print(my_list[0]) # 1
# my_list.append(100)
# print(my_list)
# my_list.insert(1, 200)
# print(my_list)
# my_list.remove(2)
# print(my_list) # 
# my_list.pop(0)
# print(my_list)
# my_list.sort()
# print(my_list)
# my_list.reverse()
# print(my_list)
# my_list.clear()
# print(my_list)
# # my_people = ['Sneha', 'Hema', 'Latha', 'Siri']
# # print(my_people[-1]) # Siri
# # print(len(my_people)) # 4
# # print(my_people[1:2]) # ['Hema', 'Latha']

# # set - a collection which is unordered, unchangeable*, and unindexed. No duplicate members.
# my_set = {6,2,7,3,4,5,1}
# # print(my_set)
# # print(len(my_set)) 
# # for i in my_set:
# #     print(i) 

# my_set.add(100)
# print(my_set)
# my_set.update([200,300,400])
# print(my_set)

# my_set.discard(3)
# print(my_set)
# my_set.remove(2)
# print(my_set)
# my_set.pop()
# print(my_set)
# my_set.clear()
# print(my_set)

# # tuple - a collection which is ordered and unchangeable. Allows duplicate members.
# my_tuple = (2,4,8,0,3,3)
# # print(my_tuple)
# # print(len(my_tuple))
# # tuple methods - count(), index()
# print(my_tuple.count(4))
# print(my_tuple.index(8))
# print(my_tuple)

# ''' Lists Assignment
# - Create a list of 5 animals called zoo
# - Delete the animal at the 3rd index.
# - Append a new animal at the end of the list
# - Delete the animal at the beginning of the list.
# - Print all the animals
# - Print only the first 3 animals '''
# zoo = ['Lion', 'Tiger', 'Elephant', 'Giraffe', 'Zebra']
# # del 3rd
# zoo.pop(2)
# print(zoo)
# # Append end
# zoo.append('Monkey')
# print(zoo)
# # Delete first
# zoo.pop(0)
# print(zoo)
# # print first 3
# print(zoo[:3])

# # boolean - a data type that can only have two values: True or False. It is used to represent the truth value of an expression.
# like_coffee = False
# like_tea = True
# print(like_coffee)
# print(type(like_coffee))
# # comparison operator -  ==, !=, >, <, >=, <=
# print(1!=1) # False
# print(1==1) # True
# print(1>2) # False
# print(1<2) # True
# print(1>=1) # True

# # logical operators - and, or, not
# print(1>3 and 1>0) # False
# print(1>3 or 1>0) # True
# print(not 1>3) # True

# # if statement - a conditional statement that allows you to execute a block of code if a condition is true. It can also have an else statement that executes a block of code if the condition is false.
# age = 20
# if age >= 18:
#     print("You are an adult.")
# else:
#     print("You are a minor.")

# '''
# If Else Assignment
# - Create a variable grade holding an integer between 0 - 100
# - Code if, elif, else statements to print the letter grade of the number grade variable
# Grades:
# A = 90 - 100
# B = 80 - 89
# C = 70-79
# D = 60 - 69
# F = 0 - 59
# Example: if grade = 87 then print('B')
# '''
# grade = 91

# if grade < 100 and grade > 90:
#     print('A')
# elif grade < 89 and grade > 80:
#     print('B')
# elif grade < 79 and grade > 70:
#     print('C')
# elif grade < 69 and grade > 60:
#     print('D')
# elif grade < 59 and grade > 0:
#     print('F')
# else:
#     print("Invalid input")

# # loop - a block of code that is executed repeatedly until a certain condition is met. There are two types of loops in python: for loop and while loop.
# # -- for loop --
# # a block of code that is executed repeatedly for a certain number of times. It is used to iterate over a sequence (list, tuple, string) or other iterable objects. 
# # The for loop in python is used to iterate over a sequence of elements. The syntax of the for loop is: for variable in sequence: block of code to be executed.
# # iterator object in python type is - string,list,tuple,dict,set,range,enumerate,zip,map,filter,iter

# # my_list = [1,2,3,4,5]
# # sum_of_my_loop = 0
# # for i in x:
# #     sum_of_my_loop += i
# # print(sum_of_my_loop) # 15

# # days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
# # for day in days:
# #     print(f"Happy {day}!")

# # # -- while loop --
# # # a while loop is a block of code that is executed repeatedly until a certain condition is met. The syntax of the while loop is: while condition: block of code to be executed.
# # i = 0
# # while i < 5:
# #     i += 1
# #     if i == 3:
# #         continue # contionue satement skips the current iteration of the loop and moves on to the next iteration. It is used to skip certain iterations of a loop based on a condition.

# #     if i == 4:
# #         pass # pass statement is a null statement in python. It is used as a placeholder for future code. It does nothing when executed. It is used to create empty blocks of code.

# #     if i == 5:
# #         break # break statement is used to exit a loop prematurely. It is used to terminate the loop when a certain condition is met. It is used to exit a loop when a certain condition is met.
# #     print(i)

# # else:
# #     print("i is no longer greater than 5")

# ''' 
# Loops Assignment
# Given: my_list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
# Create a while loop that prints all elements of the my_list variable 3 times.
# When printing the elements, use a for loop to print the elements
# However, if the element of the for loop is equal to Monday, continue without printing
# '''
# my_list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
# i=0
# while i<3:
#     i = i+1
#     for j in my_list:
#         print(j)


# for i in my_list:
#     if i == 'Monday':
#         continue
#     print(i)

# # ---Dictionary---
# # # dictionary - a collection which is unordered, changeable and indexed. No duplicate members.
# # # dictionary we declare using {} and key:value pairs. The keys are unique and the values can be of any data type. 
# # # The keys are used to access the values in the dictionary. The values can be of any data type. 
# # # The values can be a list, tuple, set, or another dictionary.

# # family= {
# #     "name":"sneha",
# #     'age':26,
# #     'city':'Dindigul'
# # }
# # # print(family)

# # # for y in family.items():
# # #     print(y)
# # print(len(family))
# # family1 = family.copy()
# # family1.pop('city')
# # print(family1)
# # print(family1.get('name'))
# # del family1
# # print(family)
# # print(family1)

# """
# my_vehicle = {
#     "model": "Ford",
#     "make": "Explorer",
#     "year": 2018,
#     "mileage": 40000
# }
# Create a for loop to print all keys and values
# Create a new variable vehicle2, which is a copy of my_vehicle
# Add a new key 'number_of_tires' to the vehicle2 variable that is equal to 4
# Delete the mileage key and value from vehicle2
# Print just the keys from vehicle2 """

# my_vehicle = {
#     "model": "Ford",
#     "make": "Explorer",
#     "year": 2018,
#     "mileage": 40000
# }
# for x,y in my_vehicle.items():
#     print(x,y)
# my_vehicle2 = my_vehicle.copy()
# my_vehicle2['number_of_tires'] = 4
# print(my_vehicle2)
# my_vehicle2.pop('mileage')
# print(my_vehicle2)