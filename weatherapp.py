
from tkinter import *
from tkinter import ttk, messagebox
import requests

API_KEY = "77fd88f192338ae793d9a0931f1e42b7"  # Replace with your API key

def data_get():
    city = city_name.get().strip()
    if not city or city == "Enter city name":
        messagebox.showwarning("Input Error", "Please enter a valid city name!")
        return
    
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    print("Request URL:", url)   # Debug
    try:
        data = requests.get(url).json()
        # print("Response:", data) # Debug

        if data.get("cod") != 200:
            messagebox.showerror("Error", f"City not found: {city}")
            return

        # Extract details
        weather = data["weather"][0]["main"]
        desc = data["weather"][0]["description"].capitalize()
        temp = f"{data['main']['temp']} °C"
        pressure = f"{data['main']['pressure']} hPa"
        humidity = f"{data['main']['humidity']} %"
        wind = f"{data['wind']['speed']} m/s"

        # # Update labels
        w_label1.config(text=weather)
        wb_label1.config(text=desc)
        temp_label1.config(text=temp)
        pre_label1.config(text=pressure)
        hum_label1.config(text=humidity)
        wind_label1.config(text=wind)
        
        city_name.set("")
        

    except Exception as e:
        messagebox.showerror("Error", f"Failed to fetch weather data:\n{e}")

# GUI Setup
win = Tk()
win.title("Weather App") 
win.config(bg="skyblue")
win.geometry("550x650")

# Title
name_label = Label(win, text="🌤 Weather App", font=("Times New Roman", 30, "bold"), bg="skyblue")
name_label.place(x=25,y=30,height=50, width=500)

city_name = StringVar()

# Editable combobox for city input
list_name = ['Pune','Mumbai','London','New York','Tokyo','Paris','Dubai','Sydney','Leeds']
com = ttk.Combobox(win, values=list_name, font=("Times New Roman", 18), textvariable=city_name)
com.set("Enter city name")   
com.place(x=25,y=100,height=50, width=500)

# Function to clear placeholder when user clicks
def clear_placeholder(event):
    if city_name.get() == "Enter city name":
        city_name.set("")

# Bind focus event to clear placeholder
com.bind("<FocusIn>", clear_placeholder)

# Button
done_button = Button(win, text="Get Weather", font=("Times New Roman", 20, "bold"), 
                     command=data_get, bg="lightgreen")
done_button.place(x=170,y=170,height=50, width=200)

# Labels for weather info
w_label = Label(win, text="Climate:", font=("Times New Roman", 18), bg="skyblue")
w_label.place(x=25,y=250,height=40, width=200)
w_label1 = Label(win, text="", font=("Times New Roman", 18), bg="skyblue")
w_label1.place(x=250,y=250,height=40, width=250)

wb_label = Label(win, text="Description:", font=("Times New Roman", 18), bg="skyblue")
wb_label.place(x=25,y=300,height=40, width=200)
wb_label1 = Label(win, text="", font=("Times New Roman", 18), bg="skyblue")
wb_label1.place(x=250,y=300,height=40, width=250)

temp_label = Label(win, text="Temperature:", font=("Times New Roman", 18), bg="skyblue")
temp_label.place(x=25,y=350,height=40, width=200)
temp_label1 = Label(win, text="", font=("Times New Roman", 18), bg="skyblue")
temp_label1.place(x=250,y=350,height=40, width=250)

pre_label = Label(win, text="Pressure:", font=("Times New Roman", 18), bg="skyblue")
pre_label.place(x=25,y=400,height=40, width=200)
pre_label1 = Label(win, text="", font=("Times New Roman", 18), bg="skyblue")
pre_label1.place(x=250,y=400,height=40, width=250)

hum_label = Label(win, text="Humidity:", font=("Times New Roman", 18), bg="skyblue")
hum_label.place(x=25,y=450,height=40, width=200)
hum_label1 = Label(win, text="", font=("Times New Roman", 18), bg="skyblue")
hum_label1.place(x=250,y=450,height=40, width=250)

wind_label = Label(win, text="Wind Speed:", font=("Times New Roman", 18), bg="skyblue")
wind_label.place(x=25,y=500,height=40, width=200)
wind_label1 = Label(win, text="", font=("Times New Roman", 18), bg="skyblue")
wind_label1.place(x=250,y=500,height=40, width=250)

win.mainloop()

