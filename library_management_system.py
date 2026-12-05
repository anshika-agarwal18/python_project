books = []

while True:
    print("\n1. Add a book")
    print("2. Show books")
    print("3. Exit")

    choice = input("Choose 1, 2, or 3: ")

    if choice == "1":
        book = input("Enter the book name: ")
        books.append(book)
        print("Book added!")

    elif choice == "2":
        if books:
            for book in books:
                print("-", book)
        else:
            print("No books added yet.")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Please choose 1, 2, or 3.")
