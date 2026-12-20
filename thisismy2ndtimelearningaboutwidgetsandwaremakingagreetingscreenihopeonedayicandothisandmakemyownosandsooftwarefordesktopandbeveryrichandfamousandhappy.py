from tkinter import *
from datetime import date

root = Tk()
root.title('----(Hamzas window 12 BETA (distro hamza codingal)... super super secret)----')
root.geometry('1920x1080')

lbl = Label(text='What are you doing here?... no one was supposed to find this.', fg= 'white', bg = '#8EF1F5', height = 1, width = 1080)

name_lbl = Label(text='Full Name', bg='#00B2B8')
name_entry = Entry()

def display():
    name = name_entry.get()
    global message
    message = 'The day you have stumbled upon this os is:'
    greet = 'Hello '+name+'\n'
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

text_box = Text(height=3)

btn = Button(text='Begin', command=display, height=1, bg='#FFDF96', fg='white')

lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

root.mainloop()

