import tkinter as tk

def calculate():
    rent = int(rent_entry.get())
    food = int(food_entry.get())
    electricity_units = int(electricity_entry.get())
    charge = int(charge_entry.get())
    persons = int(person_entry.get())

    total_bill = electricity_units * charge
    total_expense = rent + food + total_bill
    per_person = total_expense / persons

    result_label.config(text=f"Each person pays: ₹{per_person:.2f}")
    
root = tk.Tk()
root.title("Hostel Expense Splitter")
root.geometry("300x300")

tk.Label(root, text="Rent").pack()
rent_entry = tk.Entry(root)
rent_entry.pack()

tk.Label(root, text="Food Expense").pack()
food_entry = tk.Entry(root)
food_entry.pack()

tk.Label(root, text="Electricity Units").pack()
electricity_entry = tk.Entry(root)
electricity_entry.pack()

tk.Label(root, text="Charge per Unit").pack()
charge_entry = tk.Entry(root)
charge_entry.pack()

tk.Label(root, text="Number of Persons").pack()
person_entry = tk.Entry(root)
person_entry.pack()

tk.Button(root, text="Calculate", command=calculate).pack(pady=10)

result_label = tk.Label(root, text="")
result_label.pack()


root.mainloop()