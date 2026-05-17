for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print("TrikiTraka")
    elif i % 3 == 0:
        print("Triki")
    elif i % 5 == 0:
        print("Traka")
    else:
        print(i)
