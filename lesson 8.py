# try:
#     print("Start code")
#     print(error)
#     print("No errors")
# except:
#     print("We have an error")
#
# print("Code here after try except")





#
# try:
#     print("Some code")
#      print(error)
#     print(10/0)
#     print("some code without errors")
# except NameError:
#     print("We have NameError")
# except ZeroDivisionError:
#     print("We have Zero Division")
#
# print("Code after capsule")



# try:
#     print("Some letters")
#     print(5195)
#     print("some code without errors")
# except NameError:
#     print("We have NameError")

# name = "Oleksandr"
#
# try:
#     print(int(name))
# except ValueError:
#     print("error")
#
#
# print("Other code")




# age = input("Введіть ваш вік - ")
#
# print(int(age))
#
# try:
#     print("Вам - ", int(age), "років")
# except ValueError:
#     print("Ви ввели свій вік некоректно, введіть його числом")




# try:
#     print(10/0)
# except (NameError, ZeroDivisionError, ValueError) as error:
#     print(error)
#
# print("next code")


try:
    try:
        print("start code")
        print(error)
        print("no error")
    except SyntaxError:
        print("Wrong syntax")
except NameError as error:
    print(error)
