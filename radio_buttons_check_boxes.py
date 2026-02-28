import tkinter as tk
from tkinter import ttk
from tkinter import messagebox




def show_data():
    selected_color = color_var.get()
    message = f"Your selected color is {selected_color}"
    messagebox.showinfo("Color Choice", message)

    flowers_selected = []
    if rose_var.get():
        flowers_selected.append("rose")
    if lily_var.get():
        flowers_selected.append("lily")
    if sunflower_var.get():
        flowers_selected.append("sunflower")

    temp = ",".join(flowers_selected)

    
    message_f = f"Your selected flowers are {temp}"
    messagebox.showinfo("Flower Coice", message_f)





window = tk.Tk()
window.geometry("600x600")
window.configure(bg = "white")
window.title("Radio Buttons and Checkboxes")

#creating stringvar object for storing string data
color_var = tk.StringVar(value = "pink")

#creating booleanvar object for storing true and false data
rose_var = tk.BooleanVar(value = False)
lily_var = tk.BooleanVar(value = False)
sunflower_var = tk.BooleanVar(value = False)


choose_color_label = tk.Label(window, text = "Choose a color from the following:", bg = "white", fg = "black")
choose_color_label.pack(pady = 4)

red_color = ttk.Radiobutton(window, text = "Red", variable = color_var, value = "red")
red_color.pack(pady = 5)

pink_color = ttk.Radiobutton(window, text = "Pink", variable = color_var, value = "pink")
pink_color.pack(pady= 5)

yellow_color = ttk.Radiobutton(window, text = "Yellow", variable = color_var, value = "yellow")
yellow_color.pack(pady= 5)


#---------------------------------------------------------------------------------------------
#checkboxes
rose_checkbox = ttk.Checkbutton(window, text = "Rose", variable = rose_var)
rose_checkbox.pack(pady = 10)

lily_checkbox = ttk.Checkbutton(window, text = "Lily", variable = lily_var)
lily_checkbox.pack()

sunflower_checkbox = ttk.Checkbutton(window, text = "Sunflower", variable = sunflower_var)
sunflower_checkbox.pack(pady = 10)




submit_button = tk.Button(window, text = "submit", command= show_data)
submit_button.pack(pady = 5)









window.mainloop()