import math_utils
from math_utils import square
import string_utils
import shop_package.discount as disc
from shop_package.billing import calculate_total
from shop_package.billing import apply_tax

print("Sum", math_utils.add(5,10))
print("Subtraction", math_utils.subtract(15,5))
print("Square: ", square(5))

print("\n")

print("Capitalize Word: ", string_utils.capitalize_word("aviral"))
print("Reverse string: ", string_utils.reverse("Aviral"))
print("Lenght of String: ", string_utils.word_count("Aviral"))


# Discount Function
print("Price Rs 500 Discount of 20% : ", disc.apply_discount(500, 20))
print("Price Rs 500 after flat discount: ", disc.flat_discount(500))

# Billing Function
print("Total shopping order amount : ", calculate_total([100,200,300,400]))
print("Tax on total amount: ", apply_tax(calculate_total([100,200,300,400])))
