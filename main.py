from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

import os
import base64
import hashlib
from cryptography.fernet import Fernet, InvalidToken

screen = Tk()
screen.title("My encyription notbook")
screen.geometry("500x600")
correct_password = "yasemin"
file_name="secret_note.txt"

image = Image.open("notebook.jpg")
image = image.resize((150,100))
photo = ImageTk.PhotoImage(image)
label = Label(screen, image=photo)
label.pack(pady=20)

my_note = Label(text="enter your title",font=("arial",10,"bold"))
my_note.pack()
my_note_entry = Entry()
my_note_entry.pack()

my_secretNote = Label(text="enter your secret",font=("arial",10,"bold"))
my_secretNote.pack()
my_secretNoteText = Text(screen,height=10,width=40)
my_secretNoteText.pack()

my_key =Label(screen, text="enter master your key",font=("arial",10,"bold"))
my_key.pack()
password_entry = Entry(screen,show="*")
password_entry.pack()

def create_key(password, salt):
    key = hashlib.pbkdf2_hmac('sha256', password.encode("utf-8"),salt,600000 )
    return base64.urlsafe_b64encode(key)

def encrypt_note():
    title = my_note_entry.get()
    note = my_secretNoteText.get("1.0","end-1c")
    if not title or not note:
        messagebox.showerror("warning","enter tittle and note")
        return

    salt = os.urandom(16)
    key = create_key(correct_password, salt)
    cipher = Fernet(key)
    encrypted_note = cipher.encrypt(note.encode("utf-8"))

    with open(file_name,"w",encoding="utf-8") as file:
        file.write(title+"\n")
        file.write(salt.hex()+"\n")
        file.write(encrypted_note.decode("utf-8"))

    messagebox.showinfo("success", "Your note is encrypted")

def decrypt_note():
    password = password_entry.get()
    if password != correct_password:
        messagebox.showerror("error","wrong password")
        return
    if not os.path.exists(file_name):
        messagebox.showerror("error","no saved note!")
        return
    try:
        with open(file_name,"r",encoding="utf-8") as file:
            title = file.readline().rstrip("\n")
            salt =bytes.fromhex(file.readline().strip())
            encrypted_note = file.read().strip().encode("utf-8")
        key = create_key(password, salt)
        cipher = Fernet(key)
        decrypted_note = cipher.decrypt(encrypted_note)
        my_note_entry.delete(0,END)
        my_note_entry.insert(0,title)
        my_secretNoteText.delete("1.0",END)
        my_secretNoteText.insert("1.0",decrypted_note.decode("utf-8"))
        messagebox.showinfo("success", "note decrypted")

    except(InvalidToken,ValueError,UnicodeDecodeError):
        messagebox.showerror("error","Decryption failed")

my_button = Button(screen,text="Save & Encrypt",command=encrypt_note)
my_button.pack(pady=10)

my_botton_decrypt = Button(screen ,text="Decrypt",command=decrypt_note)
my_botton_decrypt.pack(pady=10)




screen.mainloop()