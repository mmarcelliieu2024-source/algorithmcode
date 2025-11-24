# Smart Meal Planner

This is a simple local web app built with **Python + Flask**.

It allows you to:
- Sign up (data stored locally in `users.txt`)
- Sign in
- Enter your 3 favourite meals (free text, e.g. “spinach omelette”, “fresh salad”)
- See extracted ingredients and a personalised, optimised meal schedule

The app runs **locally** on your machine at:

http://127.0.0.1:5000


---

## 🍽️ About the App

This project lets users enter their favourite meals using free text.  
The system recognises meals, extracts ingredients, and generates an efficient meal plan that:

✔ Uses ingredients before they expire  
✔ Minimises preparation time  
✔ Balances nutrition goals  

---

## 📌 Requirements

- Python 3 installed on your computer  
  Download here: https://www.python.org

📌 No database or internet connection required — everything is stored locally.

---

## 🖥️ How to Run on macOS (No Terminal Commands)

1. Download this repository as ZIP  
   Click the green **Code** button → **Download ZIP**
2. Extract the ZIP file
3. Open the folder (e.g. `smart-meal-planner`)
4. Double–click on:

start_mac.command


If macOS blocks the app, go to:  
**System Settings → Privacy & Security**  
and click **Allow Anyway** for `start_mac.command`.

---

## 🪟 How to Run on Windows (Optional)

1. Download this repository as ZIP and extract it.
2. Open the extracted folder.
3. Double–click on:

start_windows.bat


> Python must be installed and available in PATH.

---

## 📂 File Overview

| File | Description |
|------|-------------|
| `server.py` | Flask backend, meal logic, ingredient extraction |
| `index.html` | Sign In / Sign Up webpage |
| `start_mac.command` | One–click startup for macOS |
| `start_windows.bat` | One–click startup for Windows |
| `users.txt` | Created automatically (test users may be included) |

> ℹ️ `users.txt` may contain sample test data for demonstration.  
> New users will be appended automatically during Sign Up.

---

## 🎓 Educational Purpose

This project was developed as a learning exercise for:
- Local data storage
- Python + Flask
- Basic UI/UX
- Route handling and form processing
- Simple optimisation logic

It is not intended for production use.

---

## 💡 Future Improvements

- Password hashing instead of plain text
- Editable ingredient data
- User-specific expiry date system
- Nutrition-based weighting

---

### 🚀 Enjoy building your meal plan!
Made with ❤️ using Python & Flask