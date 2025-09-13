import tkinter as tk
from tkinter import messagebox
import sqlite3

class EditReservationPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg ='#f0f8ff')
        self.controller = controller
        self.res_id = None
        
        main_container = tk.Frame(self, bg='#f0f8ff', padx=30, pady=30)
        main_container.pack(expand=True, fill='both')
        
        tk.Label(main_container, text="Edit Reservation", 
                font=("Arial", 20, "bold"), bg='#f0f8ff', fg='#2c3e50').pack(pady=(0, 20))
        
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
        
        update_btn = tk.Button(button_frame, text="🔄 Update Reservation", 
                              command=self.update_reservation,
                              font=("Arial", 12, "bold"),
                              bg='#2ecc71', fg='white',
                              width=18, height=1,
                              relief='flat', cursor='hand2')
        update_btn.pack(side='left', padx=10)
        
        cancel_btn = tk.Button(button_frame, text="↩️ Back to List", 
                             command=lambda: controller.show_frame("ReservationsPage"),
                             font=("Arial", 12),
                             bg='#95a5a6', fg='white',
                             width=15, height=1,
                             relief='flat', cursor='hand2')
        cancel_btn.pack(side='left', padx=10)
    
    def set_data(self, data):
        self.res_id = data[0]
        fields = ["Name", "Flight Number", "Departure", "Destination", "Date", "Seat Number"]
        for i, field in enumerate(fields):
            self.entries[field].delete(0, tk.END)
            self.entries[field].insert(0, data[i+1])
    
    def update_reservation(self):
        data = [self.entries[field].get().strip() for field in self.entries]
        
        if any(not x for x in data):
            messagebox.showerror("Error", "All fields are required!")
            return
        
        try:
            conn = sqlite3.connect('flights.db')
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE reservations 
                SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=?
                WHERE id=?
            ''', data + [self.res_id])
            conn.commit()
            conn.close()
            
            messagebox.showinfo("Success", "Reservation updated successfully!")
            self.controller.show_frame("ReservationsPage")
            self.controller.refresh_reservations()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update reservation: {str(e)}")