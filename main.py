import tkinter as tk
from PIL import Image, ImageTk
import lottery

root = tk.Tk()
root.title("Lottery Bot")
root.geometry("300x200")
icon_image = Image.open("res/lottery.ico")
photo_image = ImageTk.PhotoImage(icon_image)
root.iconphoto(False, photo_image)

masterNum = lottery.main()

descriptionLabel = tk.Label(root, text="Based on histroical data from 2009 - present, \n" \
"here are the most probable numbers \n" \
"for each position:", font=("Arial", 10))
numLabel = tk.Label(root, text=masterNum, font=("Arial", 16))
msgLabel = tk.Label(root, text="Good luck!", font=("Arial", 8))

# Place labels in the center of the window
descriptionLabel.place(relx=0.5, rely=0.2, anchor="center")
numLabel.place(relx=0.5, rely=0.5, anchor="center")
msgLabel.place(relx=0.5, rely=0.8, anchor="center")

root.mainloop()