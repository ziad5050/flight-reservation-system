import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

class ReservationsPage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg='#f0f8ff')
        self.controller = controller
        
        main_container = tk.Frame(self, bg='#f0f8ff', padx=30, pady=30)
        main_container.pack(expand=True, fill='both')
        
        tk.Label(main_container, text="All Reservations", 
                font=("Arial", 20, "bold"), bg='#f0f8ff', fg='#2c3e50').pack(pady=(0, 20))
        
        tree_frame = tk.Frame(main_container, bg='#f0f8ff')
        tree_frame.pack(fill='both', expand=True, pady=10)
        
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        columns = ("ID", "Name", "Flight Number", "Departure", "Destination", "Date", "Seat Number")
        self.tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=12,
                                yscrollcommand=scrollbar.set, selectmode='browse')
        
        column_widths = [50, 120, 100, 100, 100, 100, 100]
        for i, col in enumerate(columns):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=column_widths[i], anchor='center')
        
        self.tree.pack(side=tk.LEFT, fill='both', expand=True)
        scrollbar.config(command=self.tree.yview)
        
        btn_frame = tk.Frame(main_container, bg='#f0f8ff')
        btn_frame.pack(pady=20)
        
        edit_btn = tk.Button(btn_frame, text="✏️ Edit Selected", 
                           command=self.edit_reservation,
                           font=("Arial", 12, "bold"),
                           bg='#3498db', fg='white',
                           width=15, height=1,
                           relief='flat', cursor='hand2')
        edit_btn.pack(side=tk.LEFT, padx=10)
        
        delete_btn = tk.Button(btn_frame, text="🗑️ Delete Selected", 
                             command=self.delete_reservation,
                             font=("Arial", 12, "bold"),
                             bg='#e74c3c', fg='white',
                             width=15, height=1,
                             relief='flat', cursor='hand2')
        delete_btn.pack(side=tk.LEFT, padx=10)
        
        back_btn = tk.Button(btn_frame, text="← Back to Home", 
                           command=lambda: controller.show_frame("HomePage"),
                           font=("Arial", 12),
                           bg='#95a5a6', fg='white',
                           width=15, height=1,
                           relief='flat', cursor='hand2')
        back_btn.pack(side=tk.LEFT, padx=10)
        
        self.refresh()
    
    def refresh(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        try:
            conn = sqlite3.connect('flights.db')
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM reservations ORDER BY id DESC")
            rows = cursor.fetchall()
            conn.close()
            
            for row in rows:
                self.tree.insert("", tk.END, values=row)
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load reservations: {str(e)}")
    
    def edit_reservation(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showerror("Error", "Please select a reservation to edit.")
            return
        
        data = self.tree.item(selected, 'values')
        self.controller.frames["EditReservationPage"].set_data(data)
        self.controller.show_frame("EditReservationPage")
    
    def delete_reservation(self):
        selected = self.tree.focus()
        if not selected:
            messagebox.showerror("Error", "Please select a reservation to delete.")
            return
        
        res_id = self.tree.item(selected, 'values')[0]
        reservation_info = f"ID: {self.tree.item(selected, 'values')[0]}\n"
        reservation_info += f"Name: {self.tree.item(selected, 'values')[1]}\n"
        reservation_info += f"Flight: {self.tree.item(selected, 'values')[2]}"
        
        if messagebox.askyesno("Confirm Deletion", 
                              f"Are you sure you want to delete this reservation?\n\n{reservation_info}"):
            try:
                conn = sqlite3.connect('flights.db')
                cursor = conn.cursor()
                cursor.execute("DELETE FROM reservations WHERE id=?", (res_id,))
                conn.commit()
                conn.close()
                self.refresh()
                messagebox.showinfo("Success", "Reservation deleted successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete reservation: {str(e)}")