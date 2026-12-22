def f3():
    int("a")
def f2():
    f3()
def f1():
    f2()
def main():
    try:
        f1()
    except Exception as e:
        print(f"something wrong: {e}")    

main()                