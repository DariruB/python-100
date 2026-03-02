from tkinter import *


def button_clicked():
    label.config(text = input.get())
    
window = Tk()
window.title('TK demo')
window.minsize(500,300)
window.config(padx=30, pady=30)

#Label
label = Label(text = 'Label', font=('Arial',24,'bold'))
label['text'] = 'New Text'
label.config(text = 'Demo')
label.grid(column= 0, row =0)

#Button    
button = Button(text='Click me', command = button_clicked)
button.grid(column=1, row=1)

new_button = Button(text='New Button')
new_button.grid(column=2, row=0)

#Entry
input = Entry(width= 10)
input.grid(column=3,row=2)












window.mainloop()