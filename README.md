do
🚀 Flask To-Do List Application
A lightweight, easy-to-use task management web application built with Flask and SQLite. Perfect for learning web development or managing your daily tasks!

🎯 Features
✅ Add tasks with descriptions

✅ Mark tasks as complete/incomplete

✅ Edit tasks anytime

✅ Delete tasks with confirmation

✅ Persistent storage using SQLite

✅ Clean, responsive UI with Bootstrap

✅ Task statistics dashboard

✅ No installation required - runs locally

🛠️ Tech Stack
Backend: Python Flask

Database: SQLite

Frontend: Bootstrap 5, HTML5, CSS3

Server: Flask Development Server

📦 Installation
Method 1: Quick Start (Recommended)
bash
# 1. Clone the repository
git clone https://github.com/yourusername/flask-todo-app.git
cd flask-todo-app

# 2. Run the setup script (Windows)
start_app.bat

# Or for Mac/Linux:
chmod +x start_app.sh
./start_app.sh
Method 2: Manual Setup
bash
# 1. Clone the repository
git clone https://github.com/yourusername/flask-todo-app.git
cd flask-todo-app

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. Install Flask
pip install flask

# 5. Run the application
python app.py
🚀 Usage
Start the application:

bash
python app.py
Open your browser and go to:

text
http://localhost:5000
Start managing your tasks:

Add new tasks using the form

Click ✓ to mark complete

Click ↶ to mark pending again

Click ✎ to edit

Click × to delete

📁 Project Structure
text
flask-todo-app/
│
├── app.py              # Main Flask application
├── todo.db             # SQLite database (auto-created)
├── requirements.txt    # Python dependencies
├── README.md          # This file
├── start_app.bat      # Windows launcher
├── start_app.sh       # Linux/Mac launcher
│
└── templates/         # HTML templates
    ├── base.html      # Base layout
    ├── index.html     # Main page
    └── edit.html      # Edit task page
🔧 API Endpoints
Method	Endpoint	Description
GET	/	Display all tasks
POST	/add	Add new task
POST	/update/<id>	Update task (complete/pending/delete)
GET	/edit/<id>	Edit task form
POST	/edit/<id>	Save edited task
🐛 Troubleshooting
Common Issues:
"ModuleNotFoundError: No module named 'flask'"

bash
pip install flask
Port 5000 already in use

bash
# Edit app.py and change the port:
app.run(debug=True, port=5001)
Database issues

bash
# Delete the database file and restart:
rm todo.db
python app.py
🤝 Contributing
Want to improve this project? Here's how:

Fork the repository

Create a feature branch (git checkout -b feature/AmazingFeature)

Commit your changes (git commit -m 'Add AmazingFeature')

Push to the branch (git push origin feature/AmazingFeature)

Open a Pull Request

Ideas for Contributions:
Add task due dates

Implement user authentication

Add task categories/tags

Export tasks to CSV/PDF

Dark mode toggle

📚 Learning Resources
Flask Official Documentation

SQLite Tutorial

Bootstrap 5 Documentation

🚀 Quick Commands Cheat Sheet
bash
# Run the app
python app.py

# Check database
sqlite3 todo.db
> .tables
> SELECT * FROM tasks;

# Freeze requirements
pip freeze > requirements.txt

# Deactivate virtual env
deactivate
📊 Features Roadmap
Basic CRUD operations

SQLite database integration

Bootstrap UI

Task due dates

Task categories

User accounts

Email reminders

Mobile app (React Native)

🎨 Customization
Want to change the look? Modify these files:

Change colors: Edit Bootstrap classes in templates/base.html

Add logo: Replace the navbar brand text with an image

Change fonts: Add Google Fonts in the <head> section

📄 License
This project is licensed under the MIT License - see the LICENSE file for details.

🙋‍♂️ Support
If you have questions or need help:

Check the Issues page

Create a new issue with your question

Email: puttabanthikruparani@gmail.com

🌟 Show Your Support
If you find this project helpful:

Give it a ⭐ on GitHub!

Share it with friends who are learning Flask

Tweet about it #FlaskTodoApp

<div align="center">
Built with ❤️ using Flask
Happy Coding! 🚀

"The secret of getting ahead is getting started." – Mark Twain

