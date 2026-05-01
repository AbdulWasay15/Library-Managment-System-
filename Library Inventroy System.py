import os

# ---------- Create Default File with 5 Books ----------

def create_default_books(filename):
    if not os.path.exists(filename):
        with open(filename, "w") as file:
             file.write("101,Python Basics,John Smith,2020,5\n")
             file.write("102,Data Structures,Ali Khan,2019,5\n")
             file.write("103,AI Introduction,Sara Ahmed,2021,5\n")
             file.write("104,Machine Learning,David Lee,2022,5\n")
             file.write("105,Cyber Security,Ahmed Raza,2023,5\n")
             print("📂 Default file with 5 books created!")


# ---------- Load Data from File ----------

def load_from_file(filename):
    books_list = []

    if not os.path.exists(filename):
        return books_list

    with open(filename, "r") as file:
        for line in file:
            data = line.strip().split(",")

            book = {
                "id": int(data[0]),
                "title": data[1],
                "author": data[2],
                "year": int(data[3]),
                "copies": int(data[4])
            }

            books_list.append(book)

    print("✅ Books loaded from file!")
    return books_list


# ---------- Save Data to File ----------

def save_to_file(books_list, filename):
    with open(filename, "w") as file:
        for book in books_list:
            line = f"{book['id']},{book['title']},{book['author']},{book['year']},{book['copies']}\n"
            file.write(line)

    print("💾 Data saved successfully!")


# ---------- Add Book ----------

def add_book(books_list):
    while True:
        try:
            book_id = int(input("Enter Book ID: "))
            title = input("Enter Title: ")
            author = input("Enter Author: ")
            year = int(input("Enter Year Published: "))

            book = {
                "id": book_id,
                "title": title,
                "author": author,
                "year": year,
                "copies": 5
            }

            books_list.append(book)
            print("✅ Book added with 5 copies!")

        except:
            print("❌ Invalid input!")

        if input("Add another book? (y/n): ").lower() != 'y':
            break


# ---------- Find Book ----------

def find_book(books_list, book_id):
    for book in books_list:
        if book["id"] == book_id:
            return book
    return None


# ---------- Borrow Book ----------

def borrow_book(books_list):
    try:
        book_id = int(input("Enter Book ID to borrow: "))
        book = find_book(books_list, book_id)

        if book:
            if book["copies"] > 0:
                book["copies"] -= 1
                print(f"📕 Borrowed! Remaining copies: {book['copies']}")
            else:
                print("❌ No copies available!")
        else:
            print("❌ Book not found!")

    except:
        print("❌ Invalid input!")


# ---------- Return Book ----------

def return_book(books_list):
    try:
        book_id = int(input("Enter Book ID to return: "))
        book = find_book(books_list, book_id)

        if book:
            if book["copies"] < 5:
                book["copies"] += 1
                print(f"📗 Returned! Available copies: {book['copies']}")
            else:
                print("❌ All copies already in library!")
        else:
            print("❌ Book not found!")

    except:
        print("❌ Invalid input!")


# ---------- Display All Books ----------

def display_all_books(books_list):
    if not books_list:
        print("📂 No books available.")
        return

    print("\n📚 Library Books:")
    for book in books_list:
        print(f"ID: {book['id']}, Title: {book['title']}, "
              f"Author: {book['author']}, Year: {book['year']}, "
              f"Copies: {book['copies']}/5")


# ---------- Show Available Books ----------

def get_available_books(books_list):
    available = [book for book in books_list if book["copies"] > 0]

    print("\n📗 Available Books:")
    if not available:
        print("No books available!")
    else:
        for book in available:
            print(f"{book['title']} by {book['author']} (Copies: {book['copies']})")


# ---------- Main Menu ----------

def main():
    filename = "library.txt"

    create_default_books(filename)
    books_list = load_from_file(filename)

    while True:
        print("\n===== Library Management System =====")
        print("1. Add Book")
        print("2. Display All Books")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Show Available Books")
        print("6. Save to File")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_book(books_list)

        elif choice == "2":
            display_all_books(books_list)

        elif choice == "3":
            borrow_book(books_list)

        elif choice == "4":
            return_book(books_list)

        elif choice == "5":
            get_available_books(books_list)

        elif choice == "6":
            save_to_file(books_list, filename)

        elif choice == "7":
            save_to_file(books_list, filename)
            print("👋 Exiting program...")
            break

        else:
            print("❌ Invalid choice!")


# ---------- Run Program ----------
main()