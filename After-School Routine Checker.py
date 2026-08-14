#In this assignment, you will build an After-School Routine Checker using Python and Tkinter. You will create a simple app that responds when you type a task, click the routine area, or press a button. The app will display the last character you typed, react to a mouse click, show a warning when no task is entered, and display the next task in your routine.
from tkinter import *

root = Tk()
root.title("After-School Routine Checker")
root.geometry("400x300")
button = Button(root, text="Check Routine", command=lambda: print("Checking routine..."))
button.pack(pady=20)
root.bind("<Key>", lambda event: print(f"Last character typed: {event.char}"))
root.bind("<Button-1>", lambda event: print("Mouse clicked!"))
from tkinter import messagebox

def check_routine():
    # Simulate checking the routine
    print("Checking routine...")
    # If no task is entered, show a warning
    messagebox.showwarning("No Task Entered", "Please enter a task before checking the routine.")

button.config(command=check_routine)
root.mainloop()