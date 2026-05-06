import customtkinter as ctk
import sqlite3
import os
from tkinter import messagebox

# The application interacts with the exact same database. 
DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'microscope_calc.db')

def init_db():
    """Initializes the database schema if it doesn't already exist."""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.executescript('''
    CREATE TABLE IF NOT EXISTS calculations (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL,
        magnification REAL NOT NULL,
        image_size REAL NOT NULL,
        unit TEXT NOT NULL DEFAULT 'mm',
        actual_size REAL NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    ''')
    conn.commit()
    conn.close()

class MicroscopeCalculatorApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configure window
        self.title("Microscope Specimen Calculator")
        self.geometry("450x500")
        
        # Set modern theme
        ctk.set_appearance_mode("System")  # Modes: "System" (standard), "Dark", "Light"
        ctk.set_default_color_theme("blue")  # Themes: "blue" (standard), "green", "dark-blue"
        
        # Initialize Database
        init_db()
        
        # Layout weights
        self.grid_columnconfigure(0, weight=1)
        
        # UI Elements
        self.title_label = ctk.CTkLabel(self, text="Specimen Size Calculator", font=ctk.CTkFont(size=24, weight="bold"))
        self.title_label.grid(row=0, column=0, padx=20, pady=(30, 20))
        
        self.username_entry = ctk.CTkEntry(self, placeholder_text="Username", height=40, font=ctk.CTkFont(size=14))
        self.username_entry.grid(row=1, column=0, padx=40, pady=10, sticky="ew")
        
        self.size_entry = ctk.CTkEntry(self, placeholder_text="Image/Specimen Size", height=40, font=ctk.CTkFont(size=14))
        self.size_entry.grid(row=2, column=0, padx=40, pady=10, sticky="ew")
        
        self.unit_var = ctk.StringVar(value="mm")
        self.unit_option = ctk.CTkOptionMenu(self, values=["mm", "µm", "nm", "cm", "dm"], variable=self.unit_var, height=40, font=ctk.CTkFont(size=14))
        self.unit_option.grid(row=3, column=0, padx=40, pady=10, sticky="ew")
        
        self.mag_entry = ctk.CTkEntry(self, placeholder_text="Magnification (e.g. 40, 100)", height=40, font=ctk.CTkFont(size=14))
        self.mag_entry.grid(row=4, column=0, padx=40, pady=10, sticky="ew")
        
        self.calc_button = ctk.CTkButton(self, text="Calculate & Save", height=45, font=ctk.CTkFont(size=15, weight="bold"), command=self.calculate_and_save)
        self.calc_button.grid(row=5, column=0, padx=40, pady=25, sticky="ew")
        
        self.result_label = ctk.CTkLabel(self, text="Real-Life Size: ---", font=ctk.CTkFont(size=18, weight="bold"), text_color=("gray10", "gray90"))
        self.result_label.grid(row=6, column=0, padx=20, pady=10)
        
    def calculate_and_save(self):
        """Calculates actual size and stores the result to SQLite"""
        username = self.username_entry.get().strip()
        size_str = self.size_entry.get().strip()
        mag_str = self.mag_entry.get().strip()
        unit = self.unit_var.get()
        
        # Validation
        if not username or not size_str or not mag_str:
            messagebox.showwarning("Input Error", "Please fill in all fields.")
            return
            
        try:
            image_size = float(size_str)
            magnification = float(mag_str)
        except ValueError:
            messagebox.showwarning("Input Error", "Image Size and Magnification must be valid numbers.")
            return
            
        if magnification <= 0:
            messagebox.showwarning("Logic Error", "Magnification must be greater than zero.")
            return
        if image_size < 0:
            messagebox.showwarning("Logic Error", "Image Size cannot be negative.")
            return
            
        # Core Calculation (Exact same as web app)
        actual_size = image_size / magnification
        
        # Format result
        formatted_result = f"{actual_size:g} {unit}"
        self.result_label.configure(text=f"Real-Life Size: {formatted_result}")
        
        # Database Insert (Exact same target DB and table)
        try:
            conn = sqlite3.connect(DATABASE)
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO calculations (username, magnification, image_size, unit, actual_size) VALUES (?, ?, ?, ?, ?)',
                (username, magnification, image_size, unit, actual_size)
            )
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Calculation saved successfully to the database!")
        except Exception as e:
            messagebox.showerror("Database Error", f"An error occurred while saving:\n{e}")

if __name__ == "__main__":
    app = MicroscopeCalculatorApp()
    app.mainloop()
