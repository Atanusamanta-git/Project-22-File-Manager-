import os

def creat_file(filename):
    try:
        with open (filename,'x') as f:
            print(f"File {filename} Creat Successfully!")
    except FileExistsError:
        print(f"File name {filename} Alrady Exsist!")
    except Exception as E:
        print("an Error occured")
def view_all_files():
    files=os.listdir
    if not files:
        print("File not found!!")
    else:
        print("File in Directory")
        for file in files:
            print(file)
def delet_file(filename):
    try:
        os.remove(filename)
        print(f"File name {filename} Remove Succesfully!")
    except FileNotFoundError:
        print("File Not Found!")
    except Exception as E:
        print("An Error Occured")
def read_file(filename):
    try:
        with open('sample.txt','r')as f:
            content=f.read()
            print(f"Read This File {filename} is :\n {content}")
    except FileNotFoundError:
        print("File Not Found!!")
    except Exception as E:
            print("An Error Occured")

def edit_file(filename):
    try:
        with open('sample.txt','a')as a:
            content=input("Enter Your Content to add: ")
            a.write(content + '\n')
            print(f"Content added to {filename} Succeddfully!")
    except FileNotFoundError:
            print("File Not Found!!")
    except Exception as E:
            print("An Error Occured")

def main():
    while True:
        print("-----FILE MANGEMENT APP-----")
        print("1. Creat File")
        print("2. View All File")
        print("3. Delet File")
        print("4. Read File")
        print("5. Edit File")
        print("6. exit")

        choice=int(input("Enter Your Choice(1-6): "))
        if choice == 1:
            filename=input("Enter Your File Name to creat: ")
            creat_file(filename)
        elif choice == 2:
            view_all_files()
        elif choice == 3:
            filename=input("Enter Your File Name to Delet: ")
            delet_file(filename)

        elif choice == 4:
            filename=input("Enter Your File Name to Read: ")
            read_file(filename)
        elif choice == 5:
            filename=input("Enter Your File Name to Edit: ")
            edit_file(filename)
        elif choice == 6:
            print("You are EXIT in app! Thank You!")
            break
        else:
            print("invalid Syntext!")

if __name__ =="__main__":
    main()