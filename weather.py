import customtkinter as ctk
from tkinter import Canvas
import requests
import random
import json
import os
API_KEY = "ecb3eaa5c976d6e97f048925ebd59c29"
USERS_FILE = "users.json"

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Premium Weather App")
app.geometry("1000x700")
app.resizable(False, False)

widgets = []

def load_users():
    if not os.path.exists(USERS_FILE):
        return {}
    with open(USERS_FILE, "r") as f:
        return json.load(f)

def save_users(data):
    with open(USERS_FILE, "w") as f:
        json.dump(data, f, indent=4)

def clear():
    for w in widgets:
        w.destroy()
    widgets.clear()

def add(w):
    widgets.append(w)
    return w

def register():
    users = load_users()

    username = reg_user.get()
    password = reg_pass.get()

    if username == "" or password == "":
        reg_status.configure(text="Fill all fields!", text_color="red")
        return

    if username in users:
        reg_status.configure(text="Username exists!", text_color="red")
        return

    users[username] = password
    save_users(users)

    reg_status.configure(text="Registered Successfully!", text_color="green")

def login():
    users = load_users()

    username = login_user.get()
    password = login_pass.get()

    if username in users and users[username] == password:
        show_home(username)
    else:
        login_status.configure(text="Invalid Login", text_color="red")

def show_login():
    clear()

    add(ctk.CTkLabel(app, text="🌦 Weather App",
                     font=("Arial", 30, "bold"))).pack(pady=30)

    global login_user, login_pass, login_status

    login_user = add(ctk.CTkEntry(app, placeholder_text="Username", width=300))
    login_user.pack(pady=10)

    login_pass = add(ctk.CTkEntry(app, placeholder_text="Password",
                                  show="*", width=300))
    login_pass.pack(pady=10)

    add(ctk.CTkButton(app, text="Login",
                      command=login, width=300)).pack(pady=10)

    add(ctk.CTkButton(app, text="Register",
                      command=show_register, width=300)).pack()

    login_status = add(ctk.CTkLabel(app, text=""))
    login_status.pack(pady=10)

def show_register():
    clear()

    add(ctk.CTkLabel(app, text="📝 Create Account",
                     font=("Arial", 30, "bold"))).pack(pady=30)

    global reg_user, reg_pass, reg_status

    reg_user = add(ctk.CTkEntry(app, placeholder_text="Username", width=300))
    reg_user.pack(pady=10)

    reg_pass = add(ctk.CTkEntry(app, placeholder_text="Password",
                                show="*", width=300))
    reg_pass.pack(pady=10)

    add(ctk.CTkButton(app, text="Create",
                      command=register, width=300)).pack(pady=10)

    add(ctk.CTkButton(app, text="Back",
                      command=show_login, width=300)).pack()

    reg_status = add(ctk.CTkLabel(app, text=""))
    reg_status.pack(pady=10)

def show_home(username):
    clear()

    add(ctk.CTkLabel(app, text=f"Welcome {username}",
                     font=("Arial", 28, "bold"))).pack(pady=20)

    add(ctk.CTkButton(app, text="🌤 Open Weather Dashboard",
                      command=show_weather,
                      width=350, height=50)).pack(pady=20)

    add(ctk.CTkButton(app, text="Logout",
                      command=show_login,
                      fg_color="red",
                      width=350, height=50)).pack()

def show_weather():
    clear()

    canvas = Canvas(app, width=1000, height=700,
                    bg="#0b1f3a", highlightthickness=0)
    canvas.place(x=0, y=0)

    # Clouds
    clouds = []
    for i in range(4):
        x = 80 + i * 220
        parts = []
        parts.append(canvas.create_oval(x, 60, x+90, 110,
                                        fill="white", outline=""))
        parts.append(canvas.create_oval(x+35, 35, x+130, 105,
                                        fill="white", outline=""))
        parts.append(canvas.create_oval(x+75, 60, x+160, 110,
                                        fill="white", outline=""))
        clouds.append({"x": x, "parts": parts, "speed": 1+i*0.3})

    # Rain
    rain = []
    for _ in range(100):
        x = random.randint(0, 1000)
        y = random.randint(0, 700)
        rain.append(canvas.create_line(x, y, x+3, y+12,
                                       fill="#7ec8ff", width=2))

    # Trees
    for x in [820, 900]:
        canvas.create_rectangle(x, 560, x+16, 640,
                                fill="brown", outline="")
        canvas.create_oval(x-28, 500, x+44, 575,
                           fill="green", outline="")

    canvas.create_rectangle(0, 650, 1000, 700,
                            fill="#1f7a1f", outline="")

    city_label = add(ctk.CTkLabel(app, text="Chennai",
                                  font=("Arial", 34, "bold"),
                                  fg_color="transparent"))
    city_label.place(x=60, y=160)

    weather_label = add(ctk.CTkLabel(app, text="🌩 29°C Thunderstorm",
                                     font=("Arial", 24),
                                     fg_color="transparent"))
    weather_label.place(x=60, y=220)

    city_entry = add(ctk.CTkEntry(app, width=250,
                                  placeholder_text="Enter city"))
    city_entry.place(x=60, y=280)

    result = add(ctk.CTkLabel(app, text="",
                              font=("Arial", 18),
                              fg_color="transparent"))
    result.place(x=60, y=340)

    def fetch():
        city = city_entry.get().strip() or "Chennai"
        try:
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
            d = requests.get(url).json()

            city_label.configure(text=d["name"])
            weather_label.configure(
                text=f"☁️ {d['main']['temp']}°C {d['weather'][0]['description'].title()}"
            )

            result.configure(
                text=f"Humidity: {d['main']['humidity']}%   Wind: {d['wind']['speed']} m/s"
            )

        except:
            result.configure(text="Error / Add API Key")

    add(ctk.CTkButton(app, text="Get Weather",
                      command=fetch,
                      width=160)).place(x=330, y=280)

    add(ctk.CTkButton(app, text="🏠 Home",
                      command=show_home,
                      width=160)).place(x=330, y=340)

    def animate():
        for c in clouds:
            for p in c["parts"]:
                canvas.move(p, c["speed"], 0)
            c["x"] += c["speed"]

            if c["x"] > 1050:
                for p in c["parts"]:
                    canvas.move(p, -1150, 0)
                c["x"] = -100

        for item in rain:
            canvas.move(item, -2, 10)
            coords = canvas.coords(item)

            if coords[1] > 700:
                x = random.randint(0, 1000)
                canvas.coords(item, x, 0, x+3, 12)

        app.after(40, animate)

    animate()

show_login()
app.mainloop()