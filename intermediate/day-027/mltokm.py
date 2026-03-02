from tkinter import *

window = Tk()
window.title('Mile to Km converter')
window.minsize(300,200)
window.config(padx=30, pady=30)
# Make grid cells expand to fill window
for i in range(3):
    window.columnconfigure(i, weight=1)
for i in range(3):
    window.rowconfigure(i, weight=1)

#Entry miles
miles = Entry(width=10)
miles.grid(column=1, row=0, sticky="nsew", padx=5, pady=5)
ml = Label(text='Miles')
ml.grid(column=2, row=0, sticky="nsew", padx=5, pady=5)

def ml_to_km(ml: float) -> float:
    """Convert miles to kilometers."""
    return ml * 1.609344

def on_click_conver():
    try:
        miles_value = float(miles.get())
        km = ml_to_km(miles_value)
        result.config(text=f'is equal to {km:.2f} Km')
    except ValueError:
        result.config(text='Please enter a valid number')

#Label with km
result = Label(text='is equal to 0 Km')
result.grid(column=1, row=1, sticky="nsew", padx=5, pady=5)

#Button convert
convert_btn = Button(text='Convert', command=on_click_conver)
convert_btn.grid(column=1, row=2, sticky="nsew", padx=5, pady=5)

window.mainloop()