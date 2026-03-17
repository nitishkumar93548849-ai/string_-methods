# string Assignment

# String Assignment

text = "Hello Nitish Welcome To Python"

print("Original String:", text)

# 1 lower()
print("lower():", text.lower())

# 2 upper()
print("upper():", text.upper())

# 3 title()
print("title():", text.title())

# 4 capitalize()
print("capitalize():", text.capitalize())

# 5 swapcase()
print("swapcase():", text.swapcase())

# 6 count()
print("count('o'):", text.count("o"))

# 7 find()
print("find('Nitish'):", text.find("Nitish"))

# 8 replace()
print("replace():", text.replace("Python", "Coding"))

# 9 startswith()
print("startswith('Hello'):", text.startswith("Hello"))

# 10 endswith()
print("endswith('Python'):", text.endswith("Python"))

# 11 split()
print("split():", text.split())

# 12 join()
words = ["I", "Love", "Python"]
print("join():", " ".join(words))

# 13 isalpha()
a = "Python"
print("isalpha():", a.isalpha())

# 14 isdigit()
b = "12345"
print("isdigit():", b.isdigit())

# 15 strip()
c = "   Hello   "
print("strip():", c.strip())

# 16 index()
print("index('nitish'):", text.index("nitish"))

# 17 rfind()
print("rfind('o'):", text.rfind("o"))

# 18 islower()
print("islower():", text.islower())

# 19 isupper()
print("isupper():", text.isupper())

# 20 istitle()
print("istitle():", text.istitle())

# 21 center()
print("center():", text.center(40))

# 22 ljust()
print("ljust():", text.ljust(40))

# 23 rjust()
print("rjust():", text.rjust(40))

# 24 zfill()
num = "50"
print("zfill():", num.zfill(5))

# 25 partition()
print("partition():", text.partition("nitish"))