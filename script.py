# my_file = open("test.txt")
# print(my_file.read())
# print(my_file.readlines())
# my_file.close()
import os

os.makedirs('write2', exist_ok=True)

with open('write2/test.txt', mode='w+') as my_file:
    text = my_file.write('hey it\'s me')
    print(text)
    # print(my_file.readlines())
