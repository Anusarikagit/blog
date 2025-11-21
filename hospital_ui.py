# # import tkinter as tk
# # from tkinter import messagebox, ttk
# # import json

# # # -------------------
# # # Data storage
# # # -------------------
# # appointments = []

# # # -------------------
# # # Tool functions
# # # -------------------

# # def collect_appointment_info(name, date, disease, email):
# #     info = {
# #         "name": name,
# #         "date": date,
# #         "disease": disease,
# #         "email": email,
# #         "status": "booked"
# #     }
# #     appointments.append(info)
# #     messagebox.showinfo("Success", f"Appointment booked for {name}")
# #     update_table()
# #     return info

# # def send_call_notification(name, disease):
# #     print(f"[Simulated Call] Notifying doctor about patient {name} with {disease}")

# # def send_email_notification(email, name, date, disease):
# #     print(f"[Simulated Email] Sending confirmation to {email} for {name}'s appointment on {date} for {disease}")

# # def cancel_appointment(name):
# #     for appt in appointments:
# #         if appt["name"].lower() == name.lower() and appt["status"] == "booked":
# #             appt["status"] = "cancelled"
# #             messagebox.showinfo("Cancelled", f"Appointment for {name} has been cancelled.")
# #             update_table()
# #             return
# #     messagebox.showerror("Error", f"No active appointment found for {name}")

# # def save_appointments_to_file(filename="appointments.json"):
# #     with open(filename, "w") as f:
# #         json.dump(appointments, f, indent=4)
# #     messagebox.showinfo("Saved", f"Appointments saved to {filename}")

# # # -------------------
# # # UI functions
# # # -------------------

# # def book_appointment():
# #     name = entry_name.get()
# #     date = entry_date.get()
# #     disease = entry_disease.get()
# #     email = entry_email.get()
    
# #     if not (name and date and disease and email):
# #         messagebox.showerror("Error", "All fields are required")
# #         return
    
# #     collect_appointment_info(name, date, disease, email)
# #     send_call_notification(name, disease)
# #     send_email_notification(email, name, date, disease)
    
# #     # Clear entries
# #     entry_name.delete(0, tk.END)
# #     entry_date.delete(0, tk.END)
# #     entry_disease.delete(0, tk.END)
# #     entry_email.delete(0, tk.END)

# # def cancel_selected():
# #     selected = table.selection()
# #     if not selected:
# #         messagebox.showerror("Error", "Select a row to cancel")
# #         return
# #     item = table.item(selected[0])
# #     name = item["values"][0]
# #     cancel_appointment(name)

# # def update_table():
# #     for row in table.get_children():
# #         table.delete(row)
# #     for appt in appointments:
# #         table.insert("", tk.END, values=(appt["name"], appt["date"], appt["disease"], appt["email"], appt["status"]))

# # # -------------------
# # # Build UI
# # # -------------------

# # root = tk.Tk()
# # root.title("Hospital Appointment Management")
# # root.geometry("700x500")

# # # Input fields
# # frame = tk.Frame(root)
# # frame.pack(pady=10)

# # tk.Label(frame, text="Name").grid(row=0, column=0, padx=5, pady=5)
# # tk.Label(frame, text="Date (YYYY-MM-DD)").grid(row=0, column=1, padx=5, pady=5)
# # tk.Label(frame, text="Disease").grid(row=0, column=2, padx=5, pady=5)
# # tk.Label(frame, text="Email").grid(row=0, column=3, padx=5, pady=5)

# # entry_name = tk.Entry(frame)
# # entry_name.grid(row=1, column=0, padx=5, pady=5)
# # entry_date = tk.Entry(frame)
# # entry_date.grid(row=1, column=1, padx=5, pady=5)
# # entry_disease = tk.Entry(frame)
# # entry_disease.grid(row=1, column=2, padx=5, pady=5)
# # entry_email = tk.Entry(frame)
# # entry_email.grid(row=1, column=3, padx=5, pady=5)

# # # Buttons
# # btn_frame = tk.Frame(root)
# # btn_frame.pack(pady=10)

# # tk.Button(btn_frame, text="Book Appointment", command=book_appointment).grid(row=0, column=0, padx=10)
# # tk.Button(btn_frame, text="Cancel Selected", command=cancel_selected).grid(row=0, column=1, padx=10)
# # tk.Button(btn_frame, text="Save & Exit", command=lambda: [save_appointments_to_file(), root.destroy()]).grid(row=0, column=2, padx=10)

# # # Table to display appointments
# # table_frame = tk.Frame(root)
# # table_frame.pack(pady=20)

# # columns = ("Name", "Date", "Disease", "Email", "Status")
# # table = ttk.Treeview(table_frame, columns=columns, show="headings", height=10)
# # for col in columns:
# #     table.heading(col, text=col)
# #     table.column(col, width=120)
# # table.pack()

# # # Start UI
# # root.mainloop()
# import tkinter as tk
# from tkinter import messagebox
# import json

# appointments = []

# def collect_appointment_info():
#     name = entry_name.get()
#     date = entry_date.get()
#     disease = entry_disease.get()
#     email = entry_email.get()
#     info = {
#         "name": name,
#         "date": date,
#         "disease": disease,
#         "email": email,
#         "status": "booked"
#     }
#     appointments.append(info)
#     messagebox.showinfo("Success", f"Appointment booked for {name}")
#     clear_entries()

# def clear_entries():
#     entry_name.delete(0, tk.END)
#     entry_date.delete(0, tk.END)
#     entry_disease.delete(0, tk.END)
#     entry_email.delete(0, tk.END)

# def view_appointments():
#     display_text.delete('1.0', tk.END)
#     if not appointments:
#         display_text.insert(tk.END, "No appointments booked.\n")
#     else:
#         for appt in appointments:
#             display_text.insert(tk.END, f"{appt}\n")

# def save_appointments():
#     with open("appointments.json", "w") as f:
#         json.dump(appointments, f, indent=4)
#     messagebox.showinfo("Saved", "Appointments saved to appointments.json")

# # Create main window
# root = tk.Tk()
# root.title("Hospital Appointment Management")

# # Entry fields and labels
# tk.Label(root, text="Patient Name").grid(row=0, column=0)
# entry_name = tk.Entry(root)
# entry_name.grid(row=0, column=1)

# tk.Label(root, text="Appointment Date (YYYY-MM-DD)").grid(row=1, column=0)
# entry_date = tk.Entry(root)
# entry_date.grid(row=1, column=1)

# tk.Label(root, text="Disease/Reason").grid(row=2, column=0)
# entry_disease = tk.Entry(root)
# entry_disease.grid(row=2, column=1)

# tk.Label(root, text="Patient Email").grid(row=3, column=0)
# entry_email = tk.Entry(root)
# entry_email.grid(row=3, column=1)

# # Buttons
# tk.Button(root, text="Book Appointment", command=collect_appointment_info).grid(row=4, column=0)
# tk.Button(root, text="View Appointments", command=view_appointments).grid(row=4, column=1)
# tk.Button(root, text="Save Appointments", command=save_appointments).grid(row=5, column=0, columnspan=2)

# # Display box
# display_text = tk.Text(root, height=10, width=50)
# display_text.grid(row=6, column=0, columnspan=2)

# root.mainloop()
import tkinter as tk
from tkinter import messagebox
import json

appointments = []

def collect_appointment_info():
    name = entry_name.get()
    date = entry_date.get()
    disease = entry_disease.get()
    email = entry_email.get()

    if not (name and date and disease and email):
        messagebox.showerror("Error", "All fields are required!")
        return

    info = {
        "name": name,
        "date": date,
        "disease": disease,
        "email": email,
        "status": "booked"
    }
    appointments.append(info)
    messagebox.showinfo("Success", f"Appointment booked for {name}")
    clear_entries()
    view_appointments()

def clear_entries():
    entry_name.delete(0, tk.END)
    entry_date.delete(0, tk.END)
    entry_disease.delete(0, tk.END)
    entry_email.delete(0, tk.END)

def view_appointments():
    display_text.config(state=tk.NORMAL)
    display_text.delete('1.0', tk.END)
    if not appointments:
        display_text.insert(tk.END, "No appointments booked.\n")
    else:
        for appt in appointments:
            appt_text = (f"Name: {appt['name']}\n"
                         f"Date: {appt['date']}\n"
                         f"Disease: {appt['disease']}\n"
                         f"Email: {appt['email']}\n"
                         f"Status: {appt['status']}\n"
                         f"{'-'*40}\n")
            display_text.insert(tk.END, appt_text)
    display_text.config(state=tk.DISABLED)

def save_appointments():
    with open("appointments.json", "w") as f:
        json.dump(appointments, f, indent=4)
    messagebox.showinfo("Saved", "Appointments saved to appointments.json")

# Create main window
root = tk.Tk()
root.title("Hospital Appointment Management")
root.geometry("600x600")
root.configure(bg="#f0f8ff")  # Light background color

title_label = tk.Label(root, text="Hospital Appointment Management", font=("Helvetica", 20, "bold"), fg="#004080", bg="#f0f8ff")
title_label.pack(pady=20)

# Frame for entry fields with padding and color
entry_frame = tk.Frame(root, bg="#e6f2ff", bd=2, relief=tk.GROOVE, padx=20, pady=20)
entry_frame.pack(pady=10, fill=tk.X, padx=50)

# Labels and entries with color and font style
labels = ["Patient Name", "Appointment Date (YYYY-MM-DD)", "Disease / Reason", "Patient Email"]
entries = []

for i, text in enumerate(labels):
    lbl = tk.Label(entry_frame, text=text, font=("Helvetica", 12, "bold"), fg="#004080", bg="#e6f2ff")
    lbl.grid(row=i, column=0, sticky="w", pady=8)

    ent = tk.Entry(entry_frame, font=("Helvetica", 12))
    ent.grid(row=i, column=1, pady=8, padx=10, sticky="ew")
    entries.append(ent)

entry_name, entry_date, entry_disease, entry_email = entries

entry_frame.columnconfigure(1, weight=1)

# Buttons frame
btn_frame = tk.Frame(root, bg="#f0f8ff")
btn_frame.pack(pady=10)

btn_style = {"font": ("Helvetica", 12, "bold"), "bg": "#007acc", "fg": "white", "activebackground": "#005b99", "width": 18, "bd": 0, "cursor": "hand2"}

btn_book = tk.Button(btn_frame, text="Book Appointment", command=collect_appointment_info, **btn_style)
btn_book.grid(row=0, column=0, padx=10)

btn_view = tk.Button(btn_frame, text="View Appointments", command=view_appointments, **btn_style)
btn_view.grid(row=0, column=1, padx=10)

btn_save = tk.Button(btn_frame, text="Save Appointments", command=save_appointments, **btn_style)
btn_save.grid(row=0, column=2, padx=10)

# Display box frame
display_frame = tk.Frame(root, bg="#f0f8ff")
display_frame.pack(pady=20, fill=tk.BOTH, expand=True, padx=50)

display_text = tk.Text(display_frame, height=15, font=("Consolas", 12), bg="#ffffff", fg="#00264d", bd=2, relief=tk.SUNKEN)
display_text.pack(fill=tk.BOTH, expand=True)
display_text.config(state=tk.DISABLED)

# Initialize by showing any existing appointments
view_appointments()

root.mainloop()
