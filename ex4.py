try:
    filename = input("Enter file name : ")

    file = open(filename, "r")
    data = file.readlines()

    if len(data) == 0:
        print("File is empty!")

    else:
        print("Total number of lines =", len(data))

    file.close()

except FileNotFoundError:
    print("File does not exist!")

finally:
    print("Operation complete!")