# 🧩 Smart Class Scheduler using Greedy Algorithm
# Author: [Rohit Mhaski]
# DAA Mini Project

import tkinter as tk
import random

# -------------------------------
# Data Setup
# -------------------------------
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer Science"]
teachers = ["Dr. Rao", "Prof. Mehta", "Ms. Iyer", "Mr. Sen", "Dr. Patil"]
rooms = ["1", "2", "3", "4", "5"]
days = ["Mon", "Tue", "Wed", "Thu", "Fri"]
slots = ["9-10", "10-11", "11-12", "1-2"]

# -------------------------------
# Greedy Timetable Generator
# -------------------------------
def create_schedule():
    schedule = {}

    for day in days:
        daily_classes = []
        available_subjects = subjects.copy()
        available_rooms = rooms.copy()
        available_teachers = teachers.copy()

        for time in slots:
            # Pick one subject, room, and teacher greedily
            if not available_subjects:
                available_subjects = subjects.copy()

            sub = random.choice(available_subjects)
            available_subjects.remove(sub)

            room = random.choice(available_rooms)
            teacher = random.choice(available_teachers)

            daily_classes.append(f"{time}: {sub} - {teacher} ({room})")

        schedule[day] = daily_classes

    show_schedule(schedule)

# -------------------------------
# Display Function
# -------------------------------
def show_schedule(schedule):
    output_box.delete(1.0, tk.END)
    output_box.insert(tk.END, "📘 Smart Class Scheduler\n")
    output_box.insert(tk.END, "-" * 60 + "\n\n")

    for day, sessions in schedule.items():
        output_box.insert(tk.END, f"{day}:\n")
        for session in sessions:
            output_box.insert(tk.END, f"   {session}\n")
        output_box.insert(tk.END, "\n")

# -------------------------------
# GUI Setup
# -------------------------------
root = tk.Tk()
root.title("Smart Class Scheduler By Rohit Mhaski")
root.geometry("750x550")
root.configure(bg="#eaf2f8")

heading = tk.Label(root, text="Smart Class Scheduler By Rohit Mhaski", font=("Verdana", 18, "bold"), bg="#eaf2f8", fg="#2e4053")
heading.pack(pady=15)

desc = tk.Label(root, text="Generate Weekly Timetable using Greedy Logic             Guided By : Prof.T.Jagyasi", font=("Arial", 11), bg="#eaf2f8")
desc.pack(pady=5)

generate_btn = tk.Button(root, text="Create Timetable", command=create_schedule,
                         bg="#3498db", fg="white", font=("Arial", 12, "bold"), padx=10, pady=5)
generate_btn.pack(pady=15)

output_box = tk.Text(root, width=85, height=20, font=("Consolas", 11), bg="#fdfefe")
output_box.pack(padx=10, pady=10)

root.mainloop()
