from registrator import *
assert password_check("12345678") is True
assert password_check("123") is False
assert get_aim("1") == "Lose Weight"
assert get_aim("2") == "Gain Muscle"
print ("Testing successful.")