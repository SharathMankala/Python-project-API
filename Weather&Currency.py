import customtkinter as ctk
import requests
from tkinter import messagebox, LEFT, Tk # Import Tkinter constants directly

# --- CONFIGURATION ---
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

# Initialize the Main Application Window
app = ctk.CTk()
app.title("API (Weather & Currency)")
app.geometry("500x550")
app.resizable(False, False)

# Create Tab View and Tabs
tab_view = ctk.CTkTabview(app, width=450, height=480)
tab_view.pack(padx=20, pady=20, fill="both", expand=True)

weather_tab = tab_view.add("🌦 Weather App")
currency_tab = tab_view.add("💱 Currency Converter")

# =========================================================================
# === 1. WEATHER APP LOGIC ================================================
# =========================================================================

def get_weather():
    city = weather_city_entry.get().strip()
    if not city:
        messagebox.showwarning("Input Error", "Please enter a city name")
        return

    url = f"https://wttr.in/{city}?format=j1"

    try:
        weather_result_label.configure(text="Fetching data...")
        app.update()
        
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        if "current_condition" not in data:
            weather_result_label.configure(text=f"Weather for: {city}\n\nCity not found or data unavailable.", text_color="red")
            return

        current = data["current_condition"][0]
        temp = current["temp_C"]
        humidity = current["humidity"]
        weather = current["weatherDesc"][0]["value"]

        weather_result_label.configure(
            text=f"📍 City: {city}\n\n🌡 Temperature: {temp} °C\n💧 Humidity: {humidity} %\n☁ Weather: {weather}",
            text_color="#4CAF50"
        )
    except requests.exceptions.RequestException as e:
        messagebox.showerror("Error", f"Unable to fetch weather data: {e}")
        weather_result_label.configure(text="Data fetch failed.", text_color="red")
    except Exception as e:
        messagebox.showerror("An Error Occurred", str(e))
        weather_result_label.configure(text="An unknown error occurred.", text_color="red")

# --- WEATHER APP UI SETUP (Inside 'weather_tab') ---
ctk.CTkLabel(weather_tab, text="🌦 Weather Application", font=("Segoe UI", 20, "bold")).pack(pady=(20, 5))
ctk.CTkLabel(weather_tab, text="Enter City Name", font=("Segoe UI", 14)).pack(pady=(20, 5))

weather_city_entry = ctk.CTkEntry(weather_tab, placeholder_text="e.g. London, Tokyo, Paris", font=("Segoe UI", 12), width=250, height=35)
weather_city_entry.pack(pady=5)

weather_get_button = ctk.CTkButton(weather_tab, text="Get Weather", font=("Segoe UI", 14, "bold"), width=180, height=40, command=get_weather)
weather_get_button.pack(pady=20)

weather_result_label = ctk.CTkLabel(weather_tab, text="Current weather will appear here.", font=("Segoe UI", 14), text_color="gray", justify=LEFT)
weather_result_label.pack(pady=15, padx=20, fill="x")

# =========================================================================
# === 2. CURRENCY CONVERTER LOGIC =========================================
# =========================================================================

def convert_currency():
    currency_convert_btn.configure(state="disabled")
    currency_result_label.configure(text="Converting...", text_color="yellow")
    app.update()

    try:
        amount = float(currency_amount_entry.get())
        from_currency = currency_from_menu.get()
        to_currency = currency_to_menu.get()

        url = "https://api.frankfurter.app/latest"
        params = {"amount": amount, "from": from_currency, "to": to_currency}

        response = requests.get(url, params=params, timeout=5)
        response.raise_for_status()
        data = response.json()

        converted = data["rates"][to_currency]
        currency_result_label.configure(
            text=f"{amount:.2f} {from_currency} = {converted:.2f} {to_currency}",
            text_color="#4CAF50"
        )
    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid number for the amount")
        currency_result_label.configure(text="Error: Invalid input.", text_color="red")
    except requests.exceptions.Timeout:
        messagebox.showerror("Timeout", "Server is taking too long to respond")
        currency_result_label.configure(text="Error: Server Timeout.", text_color="red")
    except requests.exceptions.RequestException as e:
        messagebox.showerror("Network Error", f"A network error occurred: {e}")
        currency_result_label.configure(text="Error: Network problem.", text_color="red")
    except KeyError:
         messagebox.showerror("API Error", "The currency data could not be retrieved. Check currency codes.")
         currency_result_label.configure(text="Error: API issue.", text_color="red")
    finally:
        currency_convert_btn.configure(state="normal")

# --- CURRENCY APP UI SETUP (Inside 'currency_tab') ---
ctk.CTkLabel(currency_tab, text="Currency Converter", font=("Segoe UI", 20, "bold")).pack(pady=(20, 5))
ctk.CTkLabel(currency_tab, text="Live Forex Rates", text_color="gray").pack(pady=(0, 20))

currency_amount_entry = ctk.CTkEntry(currency_tab, placeholder_text="Enter amount (e.g., 100)", height=40)
currency_amount_entry.pack(padx=40, fill="x", pady=5)

currencies = ["USD", "EUR", "INR", "GBP", "JPY", "AUD", "CAD", "CHF"]

currency_from_menu = ctk.CTkOptionMenu(currency_tab, values=currencies)
currency_from_menu.set("USD")
currency_from_menu.pack(padx=40, pady=10, fill="x")

currency_to_menu = ctk.CTkOptionMenu(currency_tab, values=currencies)
currency_to_menu.set("INR")
currency_to_menu.pack(padx=40, pady=10, fill="x")

currency_convert_btn = ctk.CTkButton(currency_tab, text="Convert", height=45, command=convert_currency)
currency_convert_btn.pack(padx=40, pady=20, fill="x")

currency_result_label = ctk.CTkLabel(currency_tab, text="Conversion result will appear here.", font=("Segoe UI", 16, "bold"), text_color="gray")
currency_result_label.pack(pady=10)

app.mainloop()