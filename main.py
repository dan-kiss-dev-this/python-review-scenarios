import utility
# import shopping.shopping_cart
from shopping.shopping_cart import buy, max
import random

print(utility.multiply(2, 5))
print(buy('chips'))
print(max())
print(dir(random))


def do_stuff(num=0):
    try:
        if num:
            return int(num) + 5
        else:
            return 'please enter a number'
    except ValueError as err:
        return err
