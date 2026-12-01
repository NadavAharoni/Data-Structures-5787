# demonstrate the max depth of recursion

def f(depth=0):
    print(depth)
    f(depth+1)

f()
