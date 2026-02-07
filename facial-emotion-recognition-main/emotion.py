"""import os
from PIL import ImageTk
from tkinter import *
from tkinter import filedialog
from tkinter.filedialog import askopenfilename
from PIL import Image
import vlc
import live_emotion
import time

def main():
    cwd = os.getcwd()
    root = Tk()
    root.config(bg="green")
    #root = Toplevel()
    frame = Frame(root)
    frame.pack()

    label1 = Label(root, text='FACIAL EMOTION RECOGNITION',font=("Arial Bold", 14))
    label1.config(fg="red")
    label1.pack()

    label1 = Label(root, text='', font=("Arial Bold", 14))
    label1.config(fg="red", bg="green")
    label1.pack()

    image = None
    photo = ImageTk.PhotoImage(image)
    label = Label(root, image=photo)
    root.image = photo  # keeping a reference!
    label.pack()

    label1 = Label(root, text='', font=("Arial Bold", 14))
    label1.config(fg="cyan", bg="green")
    label1.pack()

    def callback():
        res = live_emotion.main()
        print(res)
        image = Image.open(cwd+"/output.jpg")
        photo = ImageTk.PhotoImage(image)
        label = Label(root, image=photo)
        root.image = photo  # keep a reference!
        label.pack()
        label1 = Label(root, text=res, font=("Arial Bold", 14))
        label1.config(fg="green")
        label1.pack()

    def callback2():
        root.destroy()
        main()

    root.title('EMOLAYER')
    root.geometry('400x600')  # Size 200, 200
    root.resizable(width=True, height=True)

    Button(text='Start', command=callback).pack(side=TOP, padx=10)
    label1 = Label(root, text='', font=("Arial Bold", 14))
    label1.config(fg="cyan", bg="green")
    label1.pack()
    Button(text='Refresh', command=callback2).pack(side=TOP, padx=10)
    root.mainloop()  
main()


import os
from PIL import ImageTk, Image
from tkinter import *
from tkinter import filedialog
import vlc
import live_emotion

def main():
    cwd = os.getcwd()
    root = Tk()
    root.title('EMOLAYER - Facial Emotion Recognition')
    root.geometry('500x650')
    root.configure(bg="#f0f4f8")  # Light, calming background
    root.resizable(width=False, height=False)

    # Top Frame for title
    top_frame = Frame(root, bg="#f0f4f8", pady=20)
    top_frame.pack()

    title_label = Label(top_frame, text='FACIAL EMOTION RECOGNITION', font=("Helvetica", 18, "bold"), fg="#2a9d8f", bg="#f0f4f8")
    title_label.pack()

    # Optional: Background Image (if bg2.jpg exists)
    bg_path = os.path.join(cwd, "bg2.jpg")
    if os.path.exists(bg_path):
        try:
            image = Image.open(bg_path)
            image = image.resize((500, 250), Image.ANTIALIAS)
            photo = ImageTk.PhotoImage(image)
            image_label = Label(root, image=photo, bg="#f0f4f8")
            image_label.image = photo
            image_label.pack()
        except:
            pass

    # Middle Frame
    middle_frame = Frame(root, bg="#f0f4f8", pady=20)
    middle_frame.pack()

    result_label = Label(middle_frame, text='', font=("Helvetica", 14), fg="#264653", bg="#f0f4f8")
    result_label.pack()

    def callback():
        res = live_emotion.main()
        print(res)
        output_path = os.path.join(cwd, "output.jpg")
        if os.path.exists(output_path):
            image = Image.open(output_path)
            image = image.resize((300, 300))
            photo = ImageTk.PhotoImage(image)
            result_image = Label(root, image=photo, bg="#f0f4f8")
            result_image.image = photo
            result_image.pack()
        result_label.config(text=f"Detected Emotion: {res}", fg="#e76f51", font=("Helvetica", 14, "bold"))

    def callback2():
        root.destroy()
        main()

    # Bottom Frame with Buttons
    button_frame = Frame(root, bg="#f0f4f8", pady=20)
    button_frame.pack()

    start_btn = Button(button_frame, text='Start Detection', command=callback, font=("Helvetica", 12),
                       bg="#2a9d8f", fg="white", padx=20, pady=5, relief=RAISED, bd=3)
    start_btn.pack(pady=10)

    refresh_btn = Button(button_frame, text='Refresh', command=callback2, font=("Helvetica", 12),
                         bg="#e76f51", fg="white", padx=20, pady=5, relief=RAISED, bd=3)
    refresh_btn.pack(pady=10)

    root.mainloop()

main()
"""
import os
from PIL import ImageTk, Image
from tkinter import *
from tkinter import ttk
import live_emotion

def main():
    cwd = os.getcwd()
    root = Tk()
    root.title('Facial Emotion Recognition ')

    # ---------- FULLSCREEN MODE ----------
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    root.geometry(f"{screen_width}x{screen_height}")
    root.configure(bg="#f5f5f5")
    root.resizable(width=False, height=False)

    # ---------- FULL WINDOW BACKGROUND IMAGE ----------
    bg_path = os.path.join(cwd, "bg2.png")
    if os.path.exists(bg_path):
        bg_image = Image.open(bg_path)
        bg_image = bg_image.resize((screen_width, screen_height), Image.ANTIALIAS)
        bg_photo = ImageTk.PhotoImage(bg_image)

        background_label = Label(root, image=bg_photo)
        background_label.image = bg_photo
        background_label.place(x=0, y=0, relwidth=1, relheight=1)
    else:
        print("")

    # ---------- MAIN CONTENT FRAME OVER BACKGROUND ----------
    content_frame = Frame(root, bg="#ffffff", bd=0)
    content_frame.place(relx=0.5, rely=0.05, anchor="n")

    header = Canvas(content_frame, height=100, width=600, bg="#d8e2dc", highlightthickness=0)
    header.pack()
    header.create_text(300, 50, text="🌼 Facial Emotion Recognition 🌼", fill="#6a4c93",
                       font=("Helvetica", 20, "bold"))

    card_frame = Frame(content_frame, bg="#ffffff", bd=2, relief="groove", width=600)
    card_frame.pack(pady=10)

    result_title = Label(card_frame, text="Detected Emotion", font=("Helvetica", 16, "bold"),
                         fg="#264653", bg="#ffffff")
    result_title.pack(pady=(10, 5))

    result_label = Label(card_frame, text="", font=("Helvetica", 14),
                         fg="#e76f51", bg="#ffffff")
    result_label.pack(pady=(0, 10))

    preview_frame = Frame(content_frame, bg="#ffffff")
    preview_frame.pack(pady=10)
    image_panel = Label(preview_frame, bg="#ffffff")
    image_panel.pack()

    # ---------- BUTTON STYLING ----------
    style = ttk.Style()
    style.configure("TButton",
                    font=("Helvetica", 12, "bold"),
                    foreground="#ffffff",
                    padding=10)
    style.map("TButton",
              background=[("active", "#ffb4a2"), ("!active", "#6a4c93")])

    def callback():
        res = live_emotion.main()
        print(res)
        output_path = os.path.join(cwd, "output.jpg")
        if os.path.exists(output_path):
            img = Image.open(output_path)
            img = img.resize((250, 250))
            photo = ImageTk.PhotoImage(img)
            image_panel.configure(image=photo)
            image_panel.image = photo
        result_label.config(text=res)

    def callback2():
        root.destroy()

    # ---------- BUTTONS ----------
    button_frame = Frame(content_frame, bg="#ffffff")
    button_frame.pack(pady=20)

    start_btn = ttk.Button(button_frame, text="🎥 Start Detection", style="Red.TButton", command=callback)
    start_btn.grid(row=0, column=0, padx=15)

    refresh_btn = ttk.Button(button_frame, text="🔄 Refresh", style="Red.TButton", command=callback2)
    refresh_btn.grid(row=0, column=1, padx=15)


    # ---------- BUTTON STYLING ----------
    style = ttk.Style()
    style.configure("Red.TButton",
                    font=("Helvetica", 12, "bold"),
                    foreground="red",
                    background="#ffffff",
                    padding=10)
    style.map("Red.TButton",
            background=[("active", "#ffb4a2"), ("!active", "#ffffff")])


    # ---------- FOOTER ----------
    footer = Label(content_frame, text="", font=("Helvetica", 10),
                   bg="#ffffff", fg="#999999")
    footer.pack(pady=10)

    root.mainloop()

# ✅ CALL main() ONLY WHEN FILE IS RUN DIRECTLY
if __name__ == "__main__":
    main()

