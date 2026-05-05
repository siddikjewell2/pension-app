# events.py
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class EventsTab:
    def __init__(self, parent, db_manager):
        self.parent = parent
        self.db = db_manager
        
        # Create the events tab
        self.create_events_tab()
    
    def create_events_tab(self):
        """ইভেন্ট ট্যাব তৈরি করুন"""
        # Event creation form
        form_frame = tk.LabelFrame(self.parent, 
                                  text="নতুন ইভেন্ট তৈরি করুন", 
                                  font=("Arial", 14, "bold"),
                                  padx=20, 
                                  pady=20)
        form_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Event title
        tk.Label(form_frame, text="ইভেন্টের নাম*:", font=("Arial", 12)).grid(row=0, column=0, sticky='w', pady=10)
        self.event_title = tk.Entry(form_frame, font=("Arial", 12), width=40)
        self.event_title.grid(row=0, column=1, pady=10)
        
        # Event date
        tk.Label(form_frame, text="তারিখ (DD/MM/YYYY)*:", font=("Arial", 12)).grid(row=1, column=0, sticky='w', pady=10)
        self.event_date = tk.Entry(form_frame, font=("Arial", 12), width=40)
        self.event_date.grid(row=1, column=1, pady=10)
        self.event_date.insert(0, datetime.now().strftime("%d/%m/%Y"))
        
        # Event location
        tk.Label(form_frame, text="স্থান*:", font=("Arial", 12)).grid(row=2, column=0, sticky='w', pady=10)
        self.event_location = tk.Entry(form_frame, font=("Arial", 12), width=40)
        self.event_location.grid(row=2, column=1, pady=10)
        
        # Event description
        tk.Label(form_frame, text="বর্ণনা:", font=("Arial", 12)).grid(row=3, column=0, sticky='w', pady=10)
        self.event_desc = tk.Text(form_frame, font=("Arial", 12), width=40, height=4)
        self.event_desc.grid(row=3, column=1, pady=10)
        
        # Save event button
        tk.Button(form_frame, text="ইভেন্ট সংরক্ষণ করুন", 
                 font=("Arial", 12, "bold"),
                 bg="#3498db",
                 fg="white",
                 command=self.save_event).grid(row=4, column=0, columnspan=2, pady=20)
        
        # Events list
        list_frame = tk.LabelFrame(self.parent, 
                                  text="ইভেন্ট তালিকা", 
                                  font=("Arial", 14, "bold"),
                                  padx=20, 
                                  pady=20)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Treeview for events
        self.event_tree = ttk.Treeview(list_frame, columns=("ID", "ইভেন্টের নাম", "তারিখ", "স্থান"), show="headings")
        
        # Define headings
        self.event_tree.heading("ID", text="ID")
        self.event_tree.heading("ইভেন্টের নাম", text="ইভেন্টের নাম")
        self.event_tree.heading("তারিখ", text="তারিখ")
        self.event_tree.heading("স্থান", text="স্থান")
        
        # Define columns
        self.event_tree.column("ID", width=50)
        self.event_tree.column("ইভেন্টের নাম", width=200)
        self.event_tree.column("তারিখ", width=100)
        self.event_tree.column("স্থান", width=150)
        
        # Add scrollbar
        scrollbar = tk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.event_tree.yview)
        self.event_tree.configure(yscrollcommand=scrollbar.set)
        
        self.event_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Load events
        self.load_events()
    
    def save_event(self):
        """ইভেন্ট সংরক্ষণ করুন"""
        title = self.event_title.get().strip()
        date = self.event_date.get().strip()
        location = self.event_location.get().strip()
        description = self.event_desc.get("1.0", tk.END).strip()
        
        if not title or not date or not location:
            messagebox.showwarning("সতর্কতা", "ইভেন্টের নাম, তারিখ এবং স্থান আবশ্যক!")
            return
        
        # Prepare data
        event_data = (title, date, location, description)
        
        # Save to database
        success, message = self.db.add_event(event_data)
        
        if success:
            messagebox.showinfo("সফল", message)
            
            # Clear form
            self.event_title.delete(0, tk.END)
            self.event_date.delete(0, tk.END)
            self.event_date.insert(0, datetime.now().strftime("%d/%m/%Y"))
            self.event_location.delete(0, tk.END)
            self.event_desc.delete("1.0", tk.END)
            
            # Refresh list
            self.load_events()
        else:
            messagebox.showerror("ত্রুটি", message)
    
    def load_events(self):
        """সকল ইভেন্ট লোড করুন"""
        # Clear existing items
        for item in self.event_tree.get_children():
            self.event_tree.delete(item)
        
        # Fetch events
        events = self.db.get_all_events()
        
        # Insert into treeview
        for event in events:
            self.event_tree.insert("", tk.END, values=event)