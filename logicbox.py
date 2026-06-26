while True:
    print("welcome to the pattern generator and number analyzer..!")
    print("1.right angle triangle..!")
    print("2. pyramid pattern..!")
    print("3.left angle triangle..!")
    print("4.analyze a range of number..!") 
    print("5. exit")
    choice = int(input("enter your choice:"))
    if choice == 1:
        print("you enter 1...!")
        rows = int(input("enter the number of rows:"))
    if rows <= 0:
        print("invalid rows..!")
        break
    print ("right angle pyramid..!")
    for i in range (1,rows+1):
          for j in range (1,i+1):
            print("*",end = " ")
          print()
    elif choice == 2:
        hprint("you choose 2")
        row = int(input("Enter the number of rows: "))
        for i in range(row):
            for space in range(row - i - 1):
                print(" ", end="")
            for j in range(2 * i + 1):
                print("*", end=" ")
            print()
    elif choice == 3:
         print("you enter 3...!")
        rows = int(input("enter the number of rows:"))
        if rows <= 0:
            print("invalid rows..!")
            break
            print("left angle triangle..!")
            for i in range (1,rows-i+1):
                for j in range (1,rows-i+1):
                    print(" ",end =" ")
                for j in range (1,i+!):
                    print("*",end = " ")
                    print()
    elif choice == 4:
         print("you enter 4...!")
        start = int(input("enter the starting number:"))
        end = int(input("enter the ending number:"))
        if end > start:
            print("end number should be greater than start number..!")
            continue
        total = 0 
        for i in range (start , end+1):
            if i == 0:
                pass
                elif i % 2 == 0:
                    print(f"number {i} is even..")
                else:
                    print(f"number{i} is odd..")
                    total = 0
                    total += i
                    print (f"total of odd numbers is {total}")
                    elif choice == 5:
                         print("you enter 5...!")
                        print("thank you for using the program..!")
                        print("exiting the program..!")
                        break
                 else:
                    print("invalid choice..!")

            

    

