def show_menu():
    print("1. Add Book")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4.All Book List")
    print("5. Exit")

books = ["Hatim","Adventure","Alif layla"]

def add_book():
    name = input("Enter book name: ")
    books.append(name)
    print(f"{len(books)}. {name} added")

def List_book():
    print(books)
for i in range(len(books)):
    print(f"{i + 1}. {books[i]}")
input("\nPress Enter to go back to menu...")

def borrow_book():
    name = input("Enter book to borrow: ")
    if name in books:
        books.remove(name)
        print("Borrowed successfully")
    else:
        print("Book not found")

while True:
    show_menu()
    choice = input("Choose: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        borrow_book()
    elif choice == "3":
        print("Feature coming soon")
    elif choice=="4":
     List_book()

    elif choice == "5":
        break
