# FolderLocker

FolderLocker is a lightweight folder-locking tool for macOS that allows you to quickly secure your folders with a password. The app uses AES encryption to protect your data and features a simple drag-and-drop GUI.

---

## Features
- Password-protected ZIP using AES encryption.
- GUI interface built with Tkinter.
- Optional deletion of original folders after locking.
- Drag-and-drop installation style DMG for macOS.
- Easy to use – no terminal commands required for end users.

---

## How to Use
1. Download `FolderLocker.dmg`.
2. Open the DMG and drag the app to your `/Applications` folder.
3. Launch FolderLocker.
4. Select the folder you want to lock.
5. Enter a password for the ZIP.
6. Optionally, choose to delete the original folder.
7. Click "Lock Folder" and your folder will be encrypted.

---

## Requirements
- macOS (for DMG executable)
- Built with Python 3
- Dependencies (for source code):
  - `tkinter`
  - `pyzipper`

---

## Developer Notes
- This project uses PyInstaller to create a standalone macOS executable.
- The encrypted ZIPs are portable and can be opened on Windows/Linux if the password is known.
- The source code is also available if you want to run it directly with Python.

---

## License
MIT License – feel free to use, modify, or distribute this project.
