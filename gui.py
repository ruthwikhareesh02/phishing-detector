import tkinter as tk
import model

def check_url():
    url = entry.get()
    result = model.predict_url(url)

    if result == 1:
        output.config(text="⚠️ Phishing URL!", fg="red")
    else:
        output.config(text="✅ Safe URL", fg="green")

root = tk.Tk()
root.title("Phishing URL Detector")

root.geometry("400x200")

entry = tk.Entry(root, width=40)
entry.pack(pady=20)

btn = tk.Button(root, text="Check URL", command=check_url)
btn.pack()

output = tk.Label(root, text="", font=("Arial", 12))
output.pack(pady=20)

root.mainloop()