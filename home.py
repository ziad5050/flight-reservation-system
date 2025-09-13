import tkinter as tk

class HomePage(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent, bg='#f0f8ff')
        self.controller = controller
        
        main_container = tk.Frame(self, bg='#f0f8ff', padx=20, pady=20)
        main_container.pack(expand=True, fill='both')
        
        header_frame = tk.Frame(main_container, bg='#f0f8ff')
        header_frame.pack(pady=(50, 30))
        
        tk.Label(header_frame, text="✈️ Flight Reservation System", 
                font=("Arial", 24, "bold"), bg='#f0f8ff', fg='#2c3e50').pack()
        
        tk.Label(header_frame, text="Book and manage your flights with ease", 
                font=("Arial", 14), bg='#f0f8ff', fg='#7f8c8d').pack(pady=10)
        
        button_frame = tk.Frame(main_container, bg='#f0f8ff')
        button_frame.pack(pady=50)
        
        book_btn = tk.Button(button_frame, text="Book Flight", 
                           command=lambda: controller.show_frame("BookingPage"),
                           font=("Arial", 14, "bold"),
                           bg='#3498db', fg='white',
                           width=20, height=2,
                           relief='flat', cursor='hand2')
        book_btn.pack(pady=15)
        
        view_btn = tk.Button(button_frame, text="View Reservations", 
                           command=lambda: controller.show_frame("ReservationsPage"),
                           font=("Arial", 14, "bold"),
                           bg='#2ecc71', fg='white',
                           width=20, height=2,
                           relief='flat', cursor='hand2')
        view_btn.pack(pady=15)