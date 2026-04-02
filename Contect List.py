#Simple Contact Book
contacts = {}
while True :
    print("<------------------------>"
          "\nPress 0) To print all contact number with name"
          "\nPress 1) To Add a new contact"
          "\nPress 2) To Remove a contact by name "
          "\nPress 3) Search Number by name "
          "\nPress 4) Exit")
    opt = int(input("Enter your option : "))

    if opt == 1:
        name = input("Enter the contact name : ")
        num = input("Enter the contact number : ")
        contacts[name] = num
        print("Added Successfully")
    elif opt ==0 :
        if len(contacts) == 0 :
            print("No contacts found")
        else :
            for name,num in contacts.items() :
                print(f"{name} : {num}")

    elif opt == 2 :
        dele = input("Enter the contact name you want to delete : ")
        if dele in contacts:
            del contacts[dele]
    elif opt == 3 :
        search = input("Enter the contact name you want to search : ")
        if search in contacts:
            print(contacts[search])
        else :
            print("Sorry there is no such contact in the list")
    elif opt == 4 :
        print("Exited from the program!")
        break
    else :
        print("Sorry there is no such contact in the list")


