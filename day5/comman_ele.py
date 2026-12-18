def main():
    list1 = [10, 20, 30, 40, 50]
    list2 = [20, 40, 60, 80, 10]

    common = []

    for i in list1:
        if i in list2:
            common.append(i)

    print("First List:", list1)
    print("Second List:", list2)
    print("Common Elements:", common)

main()