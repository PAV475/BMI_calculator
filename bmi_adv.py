# -------------------------------------------------
# Advanced BMI Calculator with GUI and Data Storage
# -------------------------------------------------

import tkinter as tk
from tkinter import messagebox
import csv
import os
from datetime import datetime
import matplotlib.pyplot as plt


# ----------- Helper Functions -----------

def calculate_bmi(weight, height):
    """Calculate BMI value."""
    return weight / (height ** 2)

def get_category(bmi):
    """Return category based on BMI value."""
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"

def save_data(weight, height, bmi, category):
    """Save BMI data into a CSV file."""
    file_exists = os.path.isfile("bmi_data.csv")
    with open("bmi_data.csv", mode="a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Date", "Weight(kg)", "Height(m)", "BMI", "Category"])
        writer.writerow([datetime.now().strftime("%Y-%m-%d %H:%M:%S"), weight, height, round(bmi, 2), category])

def show_graph():
    """Display BMI trend graph from saved data."""
    if not os.path.exists("bmi_data.csv"):
        messagebox.showinfo("No Data", "No BMI data found. Please calculate at least one BMI first.")
        return
    
    dates, bmi_values = [], []
    with open("bmi_data.csv", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            dates.append(row["Date"])
            bmi_values.append(float(row["BMI"]))

    if not bmi_values:
        messagebox.showinfo("No Data", "No BMI values to display.")
        return

    plt.figure(figsize=(8, 4))
    plt.plot(dates, bmi_values, marker='o', linestyle='-', linewidth=2)
    plt.xlabel("Date & Time")
    plt.ylabel("BMI Value")
    plt.title("BMI Trend Over Time")
    plt.xticks(rotation=30, ha='right')
    plt.tight_layout()
    plt.grid(True)
    plt.show()

def calculate_and_display():
    """Main function triggered by the Calculate button."""
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        if weight <= 0 or height <= 0:
            messagebox.showerror("Invalid Input", "Weight and height must be positive numbers.")
            return

        bmi = calculate_bmi(weight, height)
        category = get_category(bmi)
        result_label.config(text=f"BMI: {bmi:.2f}\nCategory: {category}")
        save_data(weight, height, bmi, category)
        messagebox.showinfo("Saved", "Your BMI data has been saved successfully!")
    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values.")

# ----------- GUI Setup -----------

window = tk.Tk()
window.title("Advanced BMI Calculator")
window.geometry("350x350")
window.config(bg="#F3F4F6")

# Title Label
tk.Label(window, text="BMI Calculator", font=("Helvetica", 18, "bold"), bg="#F3F4F6", fg="#1E3A8A").pack(pady=10)

# Weight Entry
tk.Label(window, text="Weight (kg):", bg="#F3F4F6").pack()
weight_entry = tk.Entry(window, width=20)
weight_entry.pack(pady=5)

# Height Entry
tk.Label(window, text="Height (m):", bg="#F3F4F6").pack()
height_entry = tk.Entry(window, width=20)
height_entry.pack(pady=5)

# Buttons
tk.Button(window, text="Calculate BMI", command=calculate_and_display, bg="#2563EB", fg="white", width=15).pack(pady=10)
tk.Button(window, text="Show Graph", command=show_graph, bg="#10B981", fg="white", width=15).pack(pady=5)

# Result Label
result_label = tk.Label(window, text="", font=("Helvetica", 12), bg="#F3F4F6", fg="#111827")
result_label.pack(pady=10)

# Run App
window.mainloop()