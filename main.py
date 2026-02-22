# Example 1

# try:
#    print("Start code")
#    print(error)
#    print("No errors")
# except:
#    print("We have an error")
#
# print("Code here after try except")


# Example 2

# try:
#    print("Some code")
#    print(error)
#    print(10/0)
#    print("Some code without errors")
# except NameError:
#     print("We have NameError")
# except ZeroDivisionError:
#     print("We have zero divison")
#
# print("Code after capsule")


# Example task

# try:
#     print("Some name")
#     print(1234)
#     print("Some errors with name")
# except NameError:
#     print("We have NameError")

# name = "Oleksandr"
#
# try:
#     print(int(name))
# except ValueError:
#     print("Error")
#
# print("Other code")

# Example task_2

# age = input("Введіть ваше вік - ")
#
# #print(int(age))
#
# try:
#     print("Вам - ", int(age), "років")
# except ValueError:
#     print("Ви ввели свій вік некоретно, введіть його числом")


# Example 3

# try:
#     print(10/0)
# except (NameError, ValueError, ZeroDivisionError) as error:
#     print(error)
#
# print("next code")


# Example 4

# try:
#     try:
#         print("Start code")
#         print(error)
#         print("No errors")
#     except SyntaxError:
#         print("Wrong syntax")
# except NameError as error:
#     print(error)