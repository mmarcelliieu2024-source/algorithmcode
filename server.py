from flask import Flask, request, send_from_directory
import itertools
import heapq
from datetime import datetime, timedelta

app = Flask(__name__)

# --- Meal graph (transition costs) - lowercased keys ---
meals_graph = {
    'omelette': {'salad': 2, 'pasta': 5},
    'salad': {'smoothie': 1, 'pasta': 2},
    'smoothie': {'dinner bowl': 3},
    'pasta': {'dinner bowl': 1},
    'dinner bowl': {}
}

# --- Simple ingredient lists for demo - lowercased keys ---
ingredients = {
    'omelette': ['Eggs', 'Milk', 'Cheese', 'Spinach'],
    'salad': ['Lettuce', 'Tomato', 'Cucumber', 'Olive oil'],
    'smoothie': ['Banana', 'Berries', 'Yogurt', 'Honey'],
    'pasta': ['Pasta', 'Tomato sauce', 'Garlic', 'Olive oil'],
    'dinner bowl': ['Rice', 'Chicken', 'Vegetables', 'Soy sauce']
}


# ---- Helper: shortest path in meals_graph (Dijkstra) ----
def shortest_path(graph, start, end):
    if start == end:
        return 0, [start]
    if start not in graph or end not in graph:
        return float('inf'), [start, end]

    heap = [(0, [start])]
    visited = {}

    while heap:
        cost, path = heapq.heappop(heap)
        node = path[-1]

        if node == end:
            return cost, path

        if node in visited and visited[node] <= cost:
            continue
        visited[node] = cost

        for neighbor, w in graph.get(node, {}).items():
            heapq.heappush(heap, (cost + w, path + [neighbor]))

    return float('inf'), [start, end]


# ---- Helper: try to match free-text meal to known meals ----
def match_meal(user_text):
    """
    Kullanıcının yazdığı serbest metinden,
    bilinen yemek adlarına basitçe eşleşme bulur.
    """
    if not user_text:
        return None

    text = user_text.strip().lower()

    # Tam eşleşme
    if text in ingredients:
        return text

    # Metnin içinde geçen bilinen yemek ismi var mı?
    for meal_name in ingredients.keys():
        if meal_name in text:
            return meal_name

    return None


# ---- Flask routes ----

# index.html'i ana sayfada göster (Sign In / Sign Up sayfası)
@app.route("/", methods=["GET"])
def home():
    return send_from_directory(".", "index.html")


# Sign Up: users.txt dosyasına yeni kullanıcı ekler
@app.route("/signup", methods=["POST"])
def signup():
    name = request.form.get("name")
    email = request.form.get("email")
    password = request.form.get("password")

    # Basit dosya formatı: name,email,password
    with open("users.txt", "a", encoding="utf-8") as f:
        f.write(f"{name},{email},{password}\n")

    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Signed Up</title>
    </head>
    <body>
        <h1>Thanks, {name}!</h1>
        <p>Your account has been saved to <strong>users.txt</strong> on this computer.</p>
        <p><a href="/">Back to Sign In / Sign Up</a></p>
    </body>
    </html>
    """


# Sign In: users.txt dosyasından email+password kontrol eder
# Başarılı olursa: 3 favourite meal soran şık sayfaya geçirir
@app.route("/signin", methods=["POST"])
def signin():
    email = request.form.get("email")
    password = request.form.get("password")

    found = False
    user_name = None

    try:
        with open("users.txt", "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(",")
                if len(parts) != 3:
                    continue
                name, stored_email, stored_password = parts
                if stored_email == email and stored_password == password:
                    found = True
                    user_name = name
                    break
    except FileNotFoundError:
        found = False

    if not found:
        message = "Login failed ❌ (email or password incorrect)"
        return f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <title>Sign In Result</title>
        </head>
        <body>
            <h1>{message}</h1>
            <p><a href="/">Back to Sign In / Sign Up</a></p>
        </body>
        </html>
        """

    # Login başarılı -> 3 favourite meal formu göster (şık tasarımla)
    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Meal Preferences</title>
        <style>
            * {{
                box-sizing: border-box;
                font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI",
                    sans-serif;
            }}
            body {{
                margin: 0;
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                background: linear-gradient(135deg, #1f2933, #4b6cb7);
                color: #111827;
            }}
            .page {{
                width: 100%;
                max-width: 900px;
                padding: 24px;
            }}
            .header-text {{
                color: #f9fafb;
                margin-bottom: 16px;
            }}
            .header-text h1 {{
                margin: 0 0 6px;
                font-size: 1.8rem;
            }}
            .header-text p {{
                margin: 0;
                font-size: 0.95rem;
                opacity: 0.9;
            }}
            .card {{
                background: #ffffff;
                border-radius: 18px;
                padding: 22px 24px 24px;
                box-shadow: 0 20px 35px rgba(0,0,0,0.25);
            }}
            .card h2 {{
                margin: 0 0 8px;
                font-size: 1.3rem;
            }}
            .card p {{
                margin: 0 0 14px;
                font-size: 0.9rem;
                color: #6b7280;
            }}
            .goals-list {{
                margin: 0 0 14px;
                padding-left: 18px;
                font-size: 0.9rem;
                color: #4b5563;
            }}
            form {{
                margin-top: 6px;
            }}
            .field {{
                margin-bottom: 12px;
            }}
            label {{
                display: block;
                margin-bottom: 4px;
                font-size: 0.85rem;
                color: #374151;
            }}
            input[type="text"] {{
                width: 100%;
                padding: 9px 10px;
                border-radius: 10px;
                border: 1px solid #d1d5db;
                font-size: 0.95rem;
                outline: none;
            }}
            input[type="text"]:focus {{
                border-color: #4f46e5;
                box-shadow: 0 0 0 1px rgba(79,70,229,0.25);
            }}
            button {{
                margin-top: 8px;
                padding: 10px 18px;
                border-radius: 999px;
                border: none;
                background: #4f46e5;
                color: white;
                font-size: 0.95rem;
                font-weight: 600;
                cursor: pointer;
                box-shadow: 0 10px 20px rgba(79,70,229,0.35);
            }}
            button:hover {{
                background: #4338ca;
            }}
            .back-link {{
                margin-top: 16px;
                font-size: 0.85rem;
            }}
            .back-link a {{
                color: #e5e7eb;
                text-decoration: none;
                font-weight: 500;
            }}
            .back-link a:hover {{
                text-decoration: underline;
            }}
            .tip-box {{
                margin-top: 10px;
                padding: 10px 12px;
                border-radius: 10px;
                background: #f3f4ff;
                font-size: 0.85rem;
                color: #4f46e5;
            }}
        </style>
    </head>
    <body>
        <div class="page">
            <div class="header-text">
                <h1>Welcome, {user_name}!</h1>
                <p>Let’s design a personalised meal plan tailored to your favourite dishes.</p>
            </div>

            <div class="card">
                <h2>Your Meal Planning Assistant</h2>
                <p>
                    Tell us your favourite meals, and the system will build an optimised plan that:
                </p>
                <ul class="goals-list">
                    <li>Uses ingredients before their expiry date,</li>
                    <li>Minimises total preparation time,</li>
                    <li>And keeps a balanced nutritional profile.</li>
                </ul>

                <p><strong>Please enter your 3 favourite meals below:</strong></p>
                <p style="font-size:0.85rem; color:#6b7280;">
                    Tip: Use meals similar to <em>Omelette, Salad, Smoothie, Pasta, Dinner Bowl</em> so we can detect ingredients correctly.
                </p>

                <form action="/meal-plan" method="POST">
                    <input type="hidden" name="user_name" value="{user_name}">

                    <div class="field">
                        <label>Enter Favourite Meal 1</label>
                        <input type="text" name="meal1" placeholder="e.g. Spinach omelette" required>
                    </div>

                    <div class="field">
                        <label>Enter Favourite Meal 2</label>
                        <input type="text" name="meal2" placeholder="e.g. Fresh salad" required>
                    </div>

                    <div class="field">
                        <label>Enter Favourite Meal 3</label>
                        <input type="text" name="meal3" placeholder="e.g. Pasta with tomato sauce" required>
                    </div>

                    <button type="submit">Generate Meal Plan</button>
                </form>

                <div class="tip-box">
                    We will analyse your meals, extract the key ingredients and create a cooking schedule
                    that helps you use everything efficiently.
                </div>
            </div>

            <div class="back-link">
                <a href="/">⟵ Back to Sign In / Sign Up</a>
            </div>
        </div>
    </body>
    </html>
    """


# Meal plan oluşturma (şık tasarımla)
@app.route("/meal-plan", methods=["POST"])
def meal_plan():
    user_name = request.form.get("user_name", "User")
    m1 = request.form.get("meal1")
    m2 = request.form.get("meal2")
    m3 = request.form.get("meal3")

    raw_meals = [m1, m2, m3]

    # Kullanıcı metnini bilinen meal isimlerine eşle
    matched_meals = [match_meal(m) for m in raw_meals]

    # Eşleşmeyen bir meal varsa uyarı ver
    if any(m is None for m in matched_meals):
        return """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <title>Meal Plan Error</title>
        </head>
        <body>
            <h1>Could not recognise one or more meals.</h1>
            <p>Please use names similar to: Omelette, Salad, Smoothie, Pasta, Dinner Bowl.</p>
            <p><a href="/">Back to Sign In / Sign Up</a></p>
        </body>
        </html>
        """

    chosen_meals = matched_meals  # bunlar canonical (lowercase) isimler

    # --- En iyi sıralamayı bul (graph'a göre toplam geçiş maliyeti en az olan) ---
    best_order = None
    best_cost = float("inf")
    best_full_path = None

    for perm in itertools.permutations(chosen_meals):
        total_cost = 0
        full_path = [perm[0]]
        ok = True

        for i in range(len(perm) - 1):
            cost, seg_path = shortest_path(meals_graph, perm[i], perm[i + 1])
            if cost == float('inf'):
                ok = False
                break
            total_cost += cost
            full_path += seg_path[1:]  # ilk node'u tekrar etmeyelim

        if ok and total_cost < best_cost:
            best_cost = total_cost
            best_order = perm
            best_full_path = full_path

    # Eğer graph içinde uygun yol yoksa, direkt seçilen sırayı kullan
    if best_full_path is None:
        best_full_path = chosen_meals
        best_order = tuple(chosen_meals)

    # --- Ingredients listesini hazırla ---
    unique_meals = []
    for m in best_full_path:
        if m not in unique_meals:
            unique_meals.append(m)

    ingredients_html = ""
    for meal in unique_meals:
        ing_list = ingredients.get(meal, ["(no ingredients defined)"])
        display_meal = meal.title()
        ingredients_html += f"<div class='ingredient-card'><h3>{display_meal}</h3><ul>"
        for ing in ing_list:
            ingredients_html += f"<li>{ing}</li>"
        ingredients_html += "</ul></div>"

    # --- Meal plan: her meal için bir gün ve timestamp verelim ---
    start_date = datetime.now()
    plan_rows = ""
    for i, meal in enumerate(best_full_path):
        cook_time = start_date + timedelta(days=i)
        ts = cook_time.replace(hour=18, minute=0, second=0, microsecond=0)
        display_meal = meal.title()
        plan_rows += f"""
            <tr>
                <td>Day {i + 1}</td>
                <td>{ts.strftime('%Y-%m-%d')}</td>
                <td>{ts.strftime('%H:%M')}</td>
                <td>{display_meal}</td>
            </tr>
        """

    # Raw favourite meals'i chip olarak göstermek için:
    fav1, fav2, fav3 = raw_meals

    return f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Meal Plan</title>
        <style>
            * {{
                box-sizing: border-box;
                font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI",
                    sans-serif;
            }}
            body {{
                margin: 0;
                min-height: 100vh;
                display: flex;
                justify-content: center;
                align-items: center;
                background: linear-gradient(135deg, #1f2933, #4b6cb7);
                color: #111827;
            }}
            .page {{
                width: 100%;
                max-width: 1100px;
                padding: 24px;
            }}
            .header-text {{
                color: #f9fafb;
                margin-bottom: 16px;
            }}
            .header-text h1 {{
                margin: 0 0 6px;
                font-size: 1.8rem;
            }}
            .header-text p {{
                margin: 0;
                font-size: 0.95rem;
                opacity: 0.9;
            }}
            .cards {{
                display: grid;
                grid-template-columns: minmax(0, 1.1fr) minmax(0, 1.1fr);
                gap: 18px;
            }}
            @media (max-width: 900px) {{
                .cards {{
                    grid-template-columns: minmax(0, 1fr);
                }}
            }}
            .card {{
                background: #ffffff;
                border-radius: 18px;
                padding: 20px 22px 22px;
                box-shadow: 0 20px 35px rgba(0,0,0,0.25);
            }}
            .card h2 {{
                margin: 0 0 8px;
                font-size: 1.25rem;
            }}
            .card p {{
                margin: 0 0 14px;
                font-size: 0.9rem;
                color: #6b7280;
            }}
            .chip-list {{
                display: flex;
                flex-wrap: wrap;
                gap: 8px;
                margin-bottom: 14px;
            }}
            .chip {{
                background: #eef2ff;
                color: #4f46e5;
                padding: 4px 10px;
                border-radius: 999px;
                font-size: 0.8rem;
                font-weight: 500;
            }}
            .ingredients-grid {{
                display: grid;
                grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
                gap: 10px;
            }}
            @media (max-width: 900px) {{
                .ingredients-grid {{
                    grid-template-columns: minmax(0, 1fr);
                }}
            }}
            .ingredient-card {{
                background: #f9fafb;
                border-radius: 12px;
                padding: 10px 12px;
                border: 1px solid #e5e7eb;
            }}
            .ingredient-card h3 {{
                margin: 0 0 6px;
                font-size: 0.95rem;
                color: #111827;
            }}
            .ingredient-card ul {{
                margin: 0;
                padding-left: 18px;
                font-size: 0.85rem;
                color: #4b5563;
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin-top: 8px;
                font-size: 0.9rem;
            }}
            thead {{
                background: #eef2ff;
            }}
            th, td {{
                padding: 8px 10px;
                border-bottom: 1px solid #e5e7eb;
                text-align: left;
            }}
            th {{
                font-weight: 600;
                color: #374151;
            }}
            tr:last-child td {{
                border-bottom: none;
            }}
            .footer-link {{
                margin-top: 18px;
                font-size: 0.85rem;
            }}
            .footer-link a {{
                color: #e5e7eb;
                text-decoration: none;
                font-weight: 500;
            }}
            .footer-link a:hover {{
                text-decoration: underline;
            }}
        </style>
    </head>
    <body>
        <div class="page">
            <div class="header-text">
                <h1>Personalised Meal Plan for {user_name}</h1>
                <p>
                    We created a meal plan with time stamps so that you cook and use your
                    ingredients before they expire, while keeping preparation efficient and
                    nutrition balanced.
                </p>
            </div>

            <div class="cards">
                <!-- LEFT: Meals & Ingredients -->
                <div class="card">
                    <h2>Your favourite meals</h2>
                    <p>These are the meals you entered as your favourites.</p>
                    <div class="chip-list">
                        <span class="chip">{fav1}</span>
                        <span class="chip">{fav2}</span>
                        <span class="chip">{fav3}</span>
                    </div>

                    <h2>Ingredients overview</h2>
                    <p>Here are the ingredients you will be using across your meals.</p>
                    <div class="ingredients-grid">
                        {ingredients_html}
                    </div>
                </div>

                <!-- RIGHT: Optimised plan -->
                <div class="card">
                    <h2>Optimised Cooking Schedule</h2>
                    <p>
                        This schedule is based on meal transitions and preparation efficiency.
                        Each day suggests one main meal to cook at 18:00.
                    </p>
                    <table>
                        <thead>
                            <tr>
                                <th>Day</th>
                                <th>Date</th>
                                <th>Time</th>
                                <th>Meal</th>
                            </tr>
                        </thead>
                        <tbody>
                            {plan_rows}
                        </tbody>
                    </table>
                </div>
            </div>

            <div class="footer-link">
                <a href="/">⟵ Back to Sign In / Sign Up</a>
            </div>
        </div>
    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)
