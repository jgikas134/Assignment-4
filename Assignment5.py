import tkinter as tk

contacts = {
    'jsmith@mymail.com': '801-555-1223',
    'jdoe@mymail.com': '810-555-9887'
}

def lookup(email):
    if email in contacts:
        return contacts[email]
    else:
        return '** not found **'

def search():
    email = entry.get()
    phone = lookup(email)
    result.config(text=phone)

window = tk.Tk()

label = tk.Label(window, text='Enter an email address')
label.pack()

entry = tk.Entry(window)
entry.pack()

button = tk.Button(window, text='Lookup', command=search)
button.pack()

result = tk.Label(window, text='')
result.pack()

window.mainloop()