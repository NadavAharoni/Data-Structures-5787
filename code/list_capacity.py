# How many slots does a Python list (an array of references) really have?
import sys


def capacity(a):
    bytes_for_slots = sys.getsizeof(a) - sys.getsizeof([])
    return bytes_for_slots // 8     # one reference takes 8 bytes


a = []
old_capacity = 0
for i in range(100):
    a.append(i)
    new_capacity = capacity(a)
    if new_capacity != old_capacity:
        print("length:", len(a), " capacity:", new_capacity)
        old_capacity = new_capacity
