# Library Management System

books = {}

while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Issue Book")
    print("3. Return Book")
    print("4. Search Book")
    print("5. View All Books")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    # Add Book
    if choice == 1:

        isbn = input("Enter ISBN: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        books[isbn] = {
            "title": title,
            "author": author,
            "available": True
        }

        print("Book Added Successfully!")

    # Issue Book
    elif choice == 2:

        isbn = input("Enter ISBN: ")

        if isbn in books:

            if books[isbn]["available"]:

                borrower = input("Enter your Name :")

                books[isbn]["available"] = False
                print("Book Issued Successfully!")
                print("Title :", books[isbn]["title"])
            else:
                print("Book Already Issued!")

        else:
            print("Book Not Found!")

    # Return Book
    elif choice == 3:

        isbn = input("Enter ISBN: ")

        if isbn in books:

            books[isbn]["available"] = True
            print("Book Returned Successfully!")

        else:
            print("Book Not Found!")

    # Search Book
    elif choice == 4:

        title = input("Enter Book Title: ")

        found = False

        for isbn in books:

            if books[isbn]["title"].lower() == title.lower():

                print("\nISBN:", isbn)
                print("Title:", books[isbn]["title"])
                print("Author:", books[isbn]["author"])

                if books[isbn]["available"]:
                    print("Status: Available")
                else:
                    print("Status: Issued")

                found = True
            

        if found == False:
            print("Book Not Found!")

    # View All Books
    elif choice == 5:

        if len(books) == 0:
            print("No Books Available!")

        else:

            for isbn in books:

                print("\nISBN:", isbn)
                print("Title:", books[isbn]["title"])
                print("Author:", books[isbn]["author"])

                if books[isbn]["available"]:
                    print("Status: Available")
                else:
                    print("Status: Issued")

    # Exit
    elif choice == 6:

        print("Thank You!")
        break

    else:
        print("Invalid Choice!")