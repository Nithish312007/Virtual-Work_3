# ☕ Coffee Rating Application

A simple and interactive Coffee Rating Application built using **Python Flask and SQLite**. Users can explore different coffee varieties, vote for their favourites, and view updated vote counts.

## 🚀 Features

- Display a list of different coffee varieties.
- Vote for your favourite coffee.
- Automatically increase vote counts with every click.
- Store vote counts in an SQLite database.
- Preserve voting data even after refreshing the page.
- Simple and responsive coffee-themed user interface.

## 🛠️ Technologies Used

- **Frontend:** HTML, CSS
- **Backend:** Python, Flask
- **Database:** SQLite

## 📂 Project Structure

```text
Coffee_Rating/
│
├── app.py
├── coffee.db
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

*Note: `coffee.db` is automatically created when the application runs.*

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd Coffee_Rating
```

### 3. Install Flask

```bash
pip install flask
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

```text
http://127.0.0.1:5000
```

## ☕ Available Coffee Items

- Cappuccino
- Latte
- Espresso
- Mocha
- Americano
- Cold Coffee

## 🗄️ Database

The application uses SQLite to store coffee information and vote counts.

Whenever a user clicks the Vote Now button, the corresponding coffee's vote count is incremented and saved in the database.

## 🎯 Project Objective

To understand and implement database operations, backend logic, and user interaction through a simple web application.

## 👨‍💻 Author

**V. Nithish**

Computer Science and Engineering Student

---

⭐ If you like this project, consider giving it a star!
