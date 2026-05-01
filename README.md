📚 Library Inventory Management System (Python)

 📌 Project Overview

This project is a **menu-driven Library Inventory Management System** developed in Python. It allows users to manage a collection of books, including adding, borrowing, returning, and viewing available books.

The system uses **file handling** to store data permanently, so all records are saved even after closing the program.


 🎯 Features

* ➕ Add new books (each book has 5 copies by default)
* 🔍 Find books using Book ID
* 📕 Borrow books (copies decrease)
* 📗 Return books (copies increase)
* 📚 Display all books
* ✅ Show only available books
* 💾 Save data to file
* 📂 Load data from file automatically
* ⚠️ Error handling using try-except


 🧠 Concepts Used

This project demonstrates core Python concepts:

* File Handling (`open`, `read`, `write`)
* Functions
* Lists & Dictionaries
* Loops (while, for)
* Conditional Statements
* Boolean Logic
* Exception Handling

 🗂️ File Structure

project-folder/
│
├── library_management.py   # Main Python program
├── library.txt            # Data file (auto-created)
└── README.md              # Project documentation


 📂 Data Format (library.txt)

Each book is stored in this format:

BookID,Title,Author,Year,Copies

 Example:

101,Python Basics,John Smith,2020,5

 ⚙️ How to Run the Project

1️⃣ Clone the Repository

bash
git clone https://github.com/your-username/library-management-system.git

2️⃣ Navigate to Project Folder

bash
cd library-management-system

3️⃣ Run the Program

bash
python library_management.py

 📋 Menu Options

1. Add Book
2. Display All Books
3. Borrow Book
4. Return Book
5. Show Available Books
6. Save to File
7. Exit

 🔄 How It Works

* The program first checks if `library.txt` exists.
* If not, it creates a file with **5 default books**.
* Users interact with the system using a menu.
* All changes are saved back to the file.

 🚀 Future Improvements

* 🔎 Search by title or author
* 👤 User/Student management system
* 📅 Due date & fine system
* 🖥 Graphical User Interface (GUI)
* 🗄 Database integration (MySQL)

 👨‍💻 Author

**Abdul Wasay**

 📜 License

This project is for **educational purposes only**.

 ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!
