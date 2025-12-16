string = 'helllo'
amazon_cart = [
    'notebooks',
    'sunglasses',
    'toys',
    'grapes'
]

basket = [1, 2, 3, 4, 5]

# this is not returning anything as we change the value in place
new_list = basket.insert(1, 100)
print(basket)
basket.pop()
print(basket)
# basket.remove(2)
print(basket)
# adding value
basket.extend([100])
print(basket)
# basket.clear()
print(basket.index(2))

basket2 = ['a', 'b', 'c', 'd', 'e', 'd']
print('d' in basket2)
print(basket2.count('d'))
print(basket2.sort())
print(basket2)


class BigObject:
    pass


obj1 = BigObject()  # instance of class

my_range = list(range(1, 100))
print(my_range)

sentence = "this is it"
new_sentance = sentence.join(["boy"])
print(sentence, new_sentance)

a, b, *other, d = [1, 2, 3, 4, 5]
print(a, b, *other, d)
print(*other)

dictionary = {
    'a': 1,
    'b': 2
}
print(dictionary['b'])
print(1 in dictionary.values())

my_tuple = (1, 2, 3, 4, 5)
print(my_tuple[0])

my_set = {1, 2, 3, 3}
print(my_set)

is_old = False
is_licensed = True

if is_old and is_licensed:
    print('you are old enough to drive')
elif is_licensed:
    print('you have a license')
    print('you have a license3')
else:
    print('you cannot drive ')

is_friend = True
can_message = "message allowed" if is_friend else "not allowed to message"
print(can_message)

print(4 > 5)  # False
print(5 == 5)

for item in 'Zero to Mastery':
    print(item)

user = {
    'name': 'Golem',
    'age': 500
}
for item in user.items():
    print(item)

for key, value in user.items():
    print(key, value)

for item in user.keys():
    print(item)

for item in user.values():
    print(item)

my_adding = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# sum my_adding
total = 0
for item in my_adding:
    total += item
print(total)

for number in range(0, 10):
    print(number)

for index, char in enumerate("hello boy"):
    print(index, char)

i = 1
while i < 10:
    i = i + 1
    print(i)

picture = [
    [0, 0, 0, 1, 0, 0, 0],
    [0, 0, 1, 1, 1, 0, 0]
]
# a 0 is space and 1 is * make image
new_row = ''
for arr in picture:
    for item in arr:
        if item == 0:
            new_row += ' '
        else:
            new_row += '*'
    new_row += '\n'
print(new_row)


def say_hello(name):
    print(f'hello there {name}')


say_hello('bob')


def sum1(n1, n2):
    return n1 + n2


print(sum1(1, 2))


def super_add(*args):
    return sum(args)


print(super_add(1, 2, 3))


def super_add2(*args, **kwargs):
    return sum(args) + sum(kwargs.values())


print(super_add2(1, 2, 3, num1=5, num2=6))


class PlayerCharacter:
    def __init__(self, name):
        self.name = name

    def run(self):
        print('run')
        return True

    def shout(self):
        print(f'my name is {self.name}')

    @classmethod
    def adding_things(cls, num1, num2):
        return cls(num1 + num2)


player1 = PlayerCharacter('Dan')
print(player1.name)
print(player1.run())
print(player1.shout())
print(player1.adding_things(2, 3))


class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def run(self):
        print('i go running')


class Wizard(User):
    pass


wizBoy = Wizard('Joe', 30)
print(wizBoy.run())

print(dir(wizBoy))


def double_it(x):
    print(x * 2)
    return x * 2


my_list1 = [1, 2, 3]

print(list(map(double_it, my_list1)))

from functools import reduce


def accumulator(acc, item):
    print(acc, item)
    return acc + item


print(reduce(accumulator, my_list1, 0))

my_list2 = [num * 2 for num in range(0, 10) if num % 2 == 0]
print(my_list2)

from time import time


def performance(fn):
    def wrapper(*args, **kwargs):
        t1 = time()
        results = fn(*args, **kwargs)
        t2 = time()
        print(f'took {t2 - t1} ms')
        return results

    return wrapper


@performance  # is decorator
def long_time():
    for i in range(1000000):
        i * 5


long_time()


# while True:
#     try:
#         age = int(input('what is your age?'))
#     except ValueError:
#         print('please enter a number')
#     except ZeroDivisionError:
#         print('age must be over 0')
#     else:
#         break

def make_list(num):
    list = []
    for i in range(num):
        list.append(i * 2)
    return list


my_list2 = make_list(10)
print(my_list2)
