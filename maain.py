from functools import reduce
import time
import math
import os
import string
import shutil

def multiply_list(numbers):
    return reduce(lambda x, y: x * y, numbers)

nums = [2, 3, 4, 5]
print("Multiply list result:", multiply_list(nums))

def count_case(string):
    upper = sum(1 for c in string if c.isupper())
    lower = sum(1 for c in string if c.islower())
    return upper, lower

text = "Hello World!"
u, l = count_case(text)
print(f"Uppercase: {u}, Lowercase: {l}")

def is_palindrome(s):
    s = s.replace(" ", "").lower()
    return s == s[::-1]

print("Palindrome check (Madam):", is_palindrome("Madam"))
print("Palindrome check (Hello):", is_palindrome("Hello"))

def delayed_sqrt(num, milliseconds):
    time.sleep(milliseconds / 1000)
    return math.sqrt(num)

num = 25100
milliseconds = 2123
print(f"Square root of {num} after {milliseconds} milliseconds is {delayed_sqrt(num, milliseconds)}")

def all_true(tup):
    return all(tup)

print("All elements true check:", all_true((True, True, True)))
print("All elements true check:", all_true((True, False, True)))

path = "."

print("Directories:", [d for d in os.listdir(path) if os.path.isdir(os.path.join(path, d))])
print("Files:", [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))])
print("All:", os.listdir(path))

print("Path exists:", os.access(path, os.F_OK))
print("Readable:", os.access(path, os.R_OK))
print("Writable:", os.access(path, os.W_OK))
print("Executable:", os.access(path, os.X_OK))

if os.path.exists(path):
    print("Path exists:", path)
    print("Directory name:", os.path.dirname(path))
    print("Base name:", os.path.basename(path))
else:
    print("Path does not exist.")

file_path = "sample.txt"
with open(file_path, "r") as f:
    print("Number of lines in file:", len(f.readlines()))

data = ["Python", "is", "awesome"]
with open("list_to_file.txt", "w") as f:
    for item in data:
        f.write(f"{item}\n")

for letter in string.ascii_uppercase:
    open(f"{letter}.txt", "w").close()

shutil.copyfile("list_to_file.txt", "copy_list.txt")

delete_path = "copy_list.txt"
if os.path.exists(delete_path) and os.access(delete_path, os.W_OK):
    os.remove(delete_path)
    print(f"{delete_path} deleted successfully.")
else:
    print("Cannot delete file or file does not exist.")
