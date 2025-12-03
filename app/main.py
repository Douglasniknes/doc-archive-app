# Απλό demo GUI (customtkinter)
import sys
try:
    import customtkinter as ctk
except Exception:
    import tkinter as tk
    from tkinter import messagebox
    tk.messagebox = messagebox
    print("customtkinter δεν βρέθηκε — χρησιμοποιείται tkinter fallback")

def run():
    try:
        import customtkinter as ctk
        ctk.set_appearance_mode("System")
        ctk.set_default_color_theme("blue")
        app = ctk.CTk()
        app.geometry("800x600")
        app.title("Document Archive - Demo")
        header = ctk.CTkLabel(app, text="Document Archive - Demo", font=("Arial", 18))
        header.pack(padx=20, pady=20)
        app.mainloop()
    except Exception:
        root = tk.Tk()
        root.title("Document Archive - Demo (tkinter fallback)")
        tk.Label(root, text="Document Archive - Demo (fallback)", font=("Arial", 16)).pack(padx=20, pady=20)
        root.mainloop()

if __name__ == "__main__":
    run()
