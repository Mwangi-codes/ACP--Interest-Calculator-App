import tkinter as tk

root = tk.Tk()
root.title("Simple Interest Calculator App")
root.geometry("400x400")
root.resizable(False, False)

def calculate():
    try:
        p = float(principal_entry.get())
        t = float(time_entry.get())
        r = float(rate_entry.get())

        si = (p * t * r) / 100
        si_label.config(text=f"{si:.2f}")
    except ValueError:
        si_label.config(text="Invalid")

heading = tk.Label(root, text="Simple Interest Calculator", font=("Arial", 16, "bold"))
heading.pack(pady=20)

input_frame = tk.Frame(root)
input_frame.pack(pady=15)

labels = ["Principal", "Time (years)", "Rate (%)"]
entries = []

for i, text in enumerate(labels):
    tk.Label(input_frame, text=text).grid(row=i, column=0, padx=10, pady=5, sticky="e")
    entry = tk.Entry(input_frame)
    entry.grid(row=i, column=1, pady=5)
    entries.append(entry)

principal_entry, time_entry, rate_entry = entries

calc_btn = tk.Button(root, text="Calculate", command=calculate)
calc_btn.pack(pady=20)

result_frame = tk.Frame(root)
result_frame.pack(pady=15)

tk.Label(result_frame, text="Simple Interest:").grid(row=0, column=0, padx=10, pady=5)
si_label = tk.Label(result_frame, text="0.00")
si_label.grid(row=0, column=1)

root.mainloop()