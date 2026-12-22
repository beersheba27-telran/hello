def f3():
    for _ in range(1000000000):
        pass
    int("a")
def f2():
    f3()
def f1():
    f2()
def main():
    try:
        f1()
    except Exception as e:
        print(f"something wrong: {e.__repr__()}") 
    except KeyboardInterrupt as e:
        print("KeyboardInterrupt")       

main()                