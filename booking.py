import tkinter as tk
from tkinter import messagebox
import sqlite3

class BookingPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg='#f0f8ff')
        self.controller = controller
        
        main_container = tk.Frame(self, bg='#f0f8ff', padx=30, pady=30)
        main_container.pack(expand=True, fill='both')
        
        tk.Label(main_container, text="Book a Flight", 
                font=("Arial", 20, "bold"), bg='#f0f8ff', fg='#2c3e50').pack(pady=(0, 30))
        
        form_frame = tk.Frame(main_container, bg='white', relief='raised', bd=1, padx=30, pady=30)
        form_frame.pack(pady=20)
        
        fields = ["Name", "Flight Number", "Departure", "Destination", "Date", "Seat Number"]
        self.entries = {}
        
        for field in fields:
            field_frame = tk.Frame(form_frame, bg='white')
            field_frame.pack(pady=12, fill='x')
            
            tk.Label(field_frame, text=field + ":", 
                    font=("Arial", 12), bg='white', fg='#2c3e50', width=15, anchor='w').pack(side='left')
            
            entry = tk.Entry(field_frame, font=("Arial", 12), width=25, relief='solid', bd=1)
            entry.pack(side='left', padx=(10, 0))
            self.entries[field] = entry
        
        button_frame = tk.Frame(main_container, bg='#f0f8ff')
        button_frame.pack(pady=20)
        
        submit_btn = tk.Button(button_frame, text="Submit Booking", 
                              command=self.submit_booking,
                              font=("Arial", 12, "bold"),
                              bg='#3498db', fg='white',
                              width=15, height=1,
                              relief='flat', cursor='hand2')
        submit_btn.pack(side='left', padx=10)
        
        back_btn = tk.Button(button_frame, text="Back to Home", 
                            command=lambda: controller.show_frame("HomePage"),
                            font=("Arial", 12),
                            bg='#95a5a6', fg='white',
                            width=15, height=1,
                            relief='flat', cursor='hand2')
        back_btn.pack(side='left', padx=10)
    
    def submit_booking(self):
        data = [self.entries[field].get().strip() for field in self.entries]
        
        if any(not x for x in data):
            messagebox.showerror("Error", "All fields are required!")
            return
        
        try:
            conn = sqlite3.connect('flights.db')
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO reservations (name, flight_number, departure, destination, date, seat_number)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', data)
            conn.commit()
            conn.close()
            
            messagebox.showinfo("Success", "Flight booked successfully!")
            
            for entry in self.entries.values():
                entry.delete(0, tk.END)
            
            self.controller.show_frame("HomePage")
            
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")