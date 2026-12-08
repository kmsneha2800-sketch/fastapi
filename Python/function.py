
# # # ---function---
# # # function - a block of code which only runs when it is called.
# # #  You can pass data, known as parameters, into a function. 
# # # A function can return data as a result.
# # def my_function():
# #     print("Hello from a function")
# # my_function()
# # def print_my_name(name, age):
# #     print("My name is: ", name)
# #     print("My age is: ", age)
# # print_my_name("Sneha", 25)

# # def my_color(color):
# #     color = 'red'
# #     print("My favorite color is: ", color)

# # color='blue'
# # print("My favorite color is: ", color)
# # my_color(color)


# # def mul_number(a,b):
# #     return a * b
# # print(mul_number(10,20))

# # def print_number(my_number):
# #     for i in my_number:
# #         print(i)
# # my_number = [2,4,7,2,1,9,8]
# # print_number(my_number)


# # def buy_item(cost_item):
# #     return cost_item + add_tax_of_item(cost_item)
# # def add_tax_of_item(cost_item):
# #     tax_of_item = 0.03
# #     return cost_item * tax_of_item

# # final_cost = buy_item(50)
# # print(final_cost)
# # print(buy_item(50))
# # print(add_tax_of_item(50))

# '''
# - Create a function that takes in 3 parameters(firstname, lastname, age) and

# returns a dictionary based on those values

# '''
# def my_details(firstname, lastname, age):
#     return {'firstname': firstname, 'lastname':lastname, 'age':age}

# detail = my_details('Sneha', 'Prabhakaran', 27)
# print(detail)

# # Type of function
# # return with value
# # (return value store it new value)
# def func3():
#     return "python"
# z = func3()
# print(z)


# no = int(input("enter a value: "))

# # factorial no
# fact = 1
# for i in range(1,no+1):
#     fact *= i
# print(f"Factorial of {no} is {fact}")


# # 2. number is prime or not
# if no <= 1:
#     print(f"{no} is not prime")
# else:
#     is_prime = True
#     for i in range(2, int(no**0.5)+1):
#         if no % i == 0:
#             is_prime = False
#             break
#         if is_prime:
#             print(f"{no} is prime")
#         else:
#             print(f"{no} is not prime")

# # 3. ip - Python 3.10.12  ot - no.c =6, no.di =4, no. sp = 3
# s = input("enter String:")
# digit = 0
# char = 0
# special = 0
# for ch in s:
#     if ch.isalpha():
#         char += 1
#     elif ch.isdigit():
#         digit += 1
#     else:
#         special += 1
# print(f"Number of Digit = {digit}")
# print(f"Number of Character = {char}")
# print(f"Number of Special = {special}")

# # 4.no is odd or even
# if no % 2 == 0:
#     print(f"{no} is EVEN ")
# else:
#     print(f"{no} is ODD")


# imports in python
# 


