import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import urllib.request, urllib.parse, json

# ================== API CONFIG ==================
API_KEY = "df6d66ee322631a129a8302e4bd95811"
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
AQI_URL = "https://api.openweathermap.org/data/2.5/air_pollution"

PLACEHOLDER_TEXT = "Enter City Name"

# ================== FUNCTIONS ==================
def get_weather():
    city = city_entry.get().strip()

    if city == "" or city == PLACEHOLDER_TEXT:
        messagebox.showwarning("Input Error", "Please enter a city name")
        return

    try:
        # -------- WEATHER DATA --------
        url = f"{WEATHER_URL}?q={urllib.parse.quote(city)}&appid={API_KEY}&units=metric"
        with urllib.request.urlopen(url) as res:
            weather = json.loads(res.read())

        if weather.get("cod") != 200:
            messagebox.showerror("Error", "City not found")
            return

        city_label.config(text=city.title())
        temp_value.config(text=f"{weather['main'].get('temp', '--')} °C")
        condition_value.config(text=weather["weather"][0].get("description", "--").title())
        humidity_value.config(text=f"{weather['main'].get('humidity', '--')} %")
        wind_value.config(text=f"{weather['wind'].get('speed', '--')} m/s")
        pressure_value.config(text=f"{weather['main'].get('pressure', '--')} hPa")

        # -------- AIR QUALITY --------
        lat = weather["coord"]["lat"]
        lon = weather["coord"]["lon"]

        aqi_url = f"{AQI_URL}?lat={lat}&lon={lon}&appid={API_KEY}"
        with urllib.request.urlopen(aqi_url) as res:
            aqi_data = json.loads(res.read())

        if "list" in aqi_data and len(aqi_data["list"]) > 0:
            aqi_num = aqi_data["list"][0]["main"]["aqi"]
            aqi_text = ["Good", "Fair", "Moderate", "Poor", "Very Poor"][aqi_num - 1]
            air_value.config(text=aqi_text)
        else:
            air_value.config(text="N/A")

    except Exception as e:
        print("ERROR:", e)
        messagebox.showerror("Error", "Unable to fetch weather data")

# -------- Placeholder --------
def clear_placeholder(e):
    if city_entry.get() == PLACEHOLDER_TEXT:
        city_entry.delete(0, tk.END)
        city_entry.config(fg="black")

def add_placeholder(e):
    if city_entry.get() == "":
        city_entry.insert(0, PLACEHOLDER_TEXT)
        city_entry.config(fg="grey")

# ================== GUI ==================
root = tk.Tk()
root.title("Weather Application System")
root.state("zoomed")

# -------- Background Image --------
bg_original = Image.open("nature.jpg")
bg_label = tk.Label(root)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)

def resize_bg(event):
    resized = bg_original.resize((event.width, event.height))
    bg_photo = ImageTk.PhotoImage(resized)
    bg_label.config(image=bg_photo)
    bg_label.image = bg_photo

root.bind("<Configure>", resize_bg)

# -------- Fonts --------
icon_font = ("Segoe MDL2 Assets", 18)
label_font = ("Segoe UI", 11)
value_font = ("Segoe UI", 13, "bold")

# -------- Header --------
tk.Label(
    root,
    text="Weather Application",
    font=("Segoe UI", 22, "bold"),
    bg="white",
    fg="#0D47A1"
).pack(pady=20)

# -------- Search --------
city_entry = tk.Entry(root, font=("Segoe UI", 16), justify="center", fg="grey")
city_entry.pack(pady=10, ipady=6, ipadx=10)
city_entry.insert(0, PLACEHOLDER_TEXT)

city_entry.bind("<FocusIn>", clear_placeholder)
city_entry.bind("<FocusOut>", add_placeholder)

tk.Button(
    root,
    text="Get Weather",
    font=("Segoe UI", 13, "bold"),
    bg="#1976D2",
    fg="white",
    command=get_weather
).pack(pady=10)

# -------- Card --------
card = tk.Frame(root, bg="white")
card.pack(pady=30)

city_label = tk.Label(
    card,
    text="City",
    font=("Segoe UI", 18, "bold"),
    bg="white",
    fg="#0D47A1"
)
city_label.pack(pady=10)

grid = tk.Frame(card, bg="white")
grid.pack(pady=15)

def info_box(r, c, icon, title):
    box = tk.Frame(grid, bg="#F5F5F5", width=180, height=110)
    box.grid(row=r, column=c, padx=15, pady=15)
    box.pack_propagate(False)

    tk.Label(box, text=icon, font=icon_font, bg="#F5F5F5").pack(pady=5)
    tk.Label(box, text=title, font=label_font, bg="#F5F5F5").pack()
    value = tk.Label(box, text="--", font=value_font, bg="#F5F5F5")
    value.pack()
    return value

# -------- 3 BOXES PER ROW --------
temp_value      = info_box(0, 0, "\uE9CA", "Temperature")
condition_value = info_box(0, 1, "\uE753", "Condition")
humidity_value  = info_box(0, 2, "\uEC54", "Humidity")

wind_value      = info_box(1, 0, "\uE7E6", "Wind Speed")
pressure_value  = info_box(1, 1, "\uE9F9", "Pressure")
air_value       = info_box(1, 2, "\uE81A", "Air Quality")

root.mainloop()
