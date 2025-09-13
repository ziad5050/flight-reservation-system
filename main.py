import tkinter as tk
from home import HomePage
from booking import BookingPage
from reservation import ReservationsPage
from editreservation import EditReservationPage

class FlightReservationApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flight Reservation System")
        self.geometry("800x600")
        self.configure(bg='#f0f8ff')
        self.resizable(True, True)
        
        container = tk.Frame(self, bg='#f0f8ff')
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)
        
        self.frames = {}
        
        for F in (HomePage, BookingPage, ReservationsPage, EditReservationPage):
            page_name = F.__name__
            frame = F(parent=container, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")
        
        self.show_frame("HomePage")
    
    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()
    
    def refresh_reservations(self):
        self.frames["ReservationsPage"].refresh()

if __name__ == "__main__":
    app = FlightReservationApp()
    app.mainloop()