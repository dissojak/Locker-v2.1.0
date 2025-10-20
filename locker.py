import os
import tkinter as tk
from tkinter import filedialog, messagebox
import pyzipper

def lock_folder():
    folder = folder_path.get()
    password = pwd.get()
    if not folder or not os.path.isdir(folder):
        messagebox.showerror("Error", "Folder not found!")
        return

    zip_name = os.path.basename(folder) + "_locked.zip"

    try:
        # Set password before writing any files
        with pyzipper.AESZipFile(zip_name, 'w', compression=pyzipper.ZIP_DEFLATED, encryption=pyzipper.WZ_AES) as zf:
            zf.setpassword(password.encode())
            for root, _, files in os.walk(folder):
                for file in files:
                    full_path = os.path.join(root, file)
                    zf.write(full_path, os.path.relpath(full_path, folder))

        # Optionally delete original folder
        if delete_var.get():
            for root, dirs, files in os.walk(folder, topdown=False):
                for f in files:
                    os.remove(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(folder)

        messagebox.showinfo("Success", f"Created: {zip_name}")
    except Exception as e:
        messagebox.showerror("Error", str(e))

def browse_folder():
    folder = filedialog.askdirectory()
    folder_path.set(folder)

root = tk.Tk()
root.title("Folder Locker")

folder_path = tk.StringVar()
pwd = tk.StringVar()
delete_var = tk.BooleanVar()

tk.Label(root, text="Folder:").grid(row=0, column=0, sticky="e")
tk.Entry(root, textvariable=folder_path, width=40).grid(row=0, column=1)
tk.Button(root, text="Browse", command=browse_folder).grid(row=0, column=2)

tk.Label(root, text="Password:").grid(row=1, column=0, sticky="e")
tk.Entry(root, textvariable=pwd, show="*").grid(row=1, column=1)

tk.Checkbutton(root, text="Delete original folder after lock", variable=delete_var).grid(row=2, column=1)

tk.Button(root, text="Lock Folder", command=lock_folder).grid(row=3, column=1)

root.mainloop()
