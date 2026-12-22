def f3():
    int("a")
def f2():
    f3()
def f1():
    f2()
def main():
    try:
        f1()
    except ValueError:
        print("something wrong")    

main()                