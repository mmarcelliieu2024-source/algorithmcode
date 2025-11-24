# Smart Meal Planner

A simple local meal planner web app built with **Python + Flask**.

It allows you to:
- Sign up (data stored locally in `users.txt`)
- Sign in
- Enter your 3 favourite meals (free text, e.g. “spinach omelette”, “fresh salad”)
- See extracted ingredients and a personalised, optimised meal schedule

The app runs **locally** on your machine at:

http://127.0.0.1:5000


---

## 🍏 Easy Launch on macOS (No Terminal Needed)

This repository includes **SmartMealPlanner.app**, a double–click macOS launcher.

### 🚀 How to Run
1. Download the project ZIP
2. Extract it
3. Open the folder (e.g. `smart-meal-planner`)
4. **Double–click `SmartMealPlanner.app`**

### 🛡 macOS security warning (first time only)
If you see the message:

> *“App cannot be opened because it is from an unidentified developer.”*

Do this:
1. Right–click the app
2. Click **Open**
3. Then click **Open** again in the popup

After this, it will open normally with a double click next time.  
_No Terminal commands, no chmod needed._

---

## 🪟 Windows Launch (Optional)

Windows users can run the app using:

start_windows.bat


Python must be installed and available in PATH.

---

## 📌 Requirements

- Python 3 must be installed  
  Download here: https://www.python.org

📌 No database or internet connection required — everything is stored locally.

---

## 📂 File Overview

| File | Description |
|------|-------------|
| `SmartMealPlanner.app` | One–click macOS launcher |
| `server.py` | Flask backend, meal logic, ingredient extraction |
| `index.html` | Sign In / Sign Up webpage |
| `start_mac.command` | (Legacy) macOS launcher script |
| `start_windows.bat` | Windows launcher script |
| `users.txt` | Created automatically (may contain sample data) |

> ℹ️ `users.txt` may contain test accounts.  
> New users are appended automatically during Sign Up.

---

## 🎓 Educational Purpose

This project was developed as a learning exercise for:
- Local data storage
- Python + Flask web development
- Basic UI/UX & HTML form handling
- Optimisation logic using graphs (meal transitions)

_Not intended for production use._

---

## 💡 Future Improvements

- Password hashing instead of plain text storage
- Custom ingredient editing
- Expiry–date tracking
- Nutrition-based optimisation

---

### 🍽️ Enjoy planning your meals!  
Made with ❤️ using Python & Flask