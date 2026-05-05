# main.py - আপডেটেড (নতুন ট্যাব সহ)
import tkinter as tk
from tkinter import ttk
from database import DatabaseManager
from registration import RegistrationTab
from members import MembersTab
from events import EventsTab
from settings import SettingsTab
from photos import PhotosTab
from notices import NoticesTab

class VeteranApp:
    def __init__(self, root):
        self.root = root
        self.root.title("অবসরপ্রাপ্ত সেনা সদস্য কমিউনিটি")
        self.root.geometry("1200x750")  # Size increased
        
        # Set default font to Times New Roman
        self.set_default_font()
        
        # Initialize database
        self.db = DatabaseManager()
        
        # Setup UI
        self.setup_ui()
        
        # Handle window closing
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def set_default_font(self):
        """ডিফল্ট ফন্ট সেট করুন"""
        default_font = ("Times New Roman", 10)
        self.root.option_add("*Font", default_font)
        
        # Configure ttk styles
        style = ttk.Style()
        style.configure("TLabel", font=("Times New Roman", 10))
        style.configure("TButton", font=("Times New Roman", 10))
        style.configure("TEntry", font=("Times New Roman", 10))
        style.configure("TCombobox", font=("Times New Roman", 10))
    
    def setup_ui(self):
        """UI সেটআপ করুন"""
        # Create main container
        main_container = tk.Frame(self.root, bg='#f0f0f0')
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Header
        header = tk.Frame(main_container, bg='#2c3e50', height=80)
        header.pack(fill=tk.X)
        header.pack_propagate(False)
        
        title = tk.Label(header, 
                        text="অবসরপ্রাপ্ত সেনা সদস্য কমিউনিটি", 
                        font=("Times New Roman", 22, "bold"),
                        fg="white",
                        bg='#2c3e50')
        title.pack(pady=20)
        
        # Create Notebook for tabs
        self.notebook = ttk.Notebook(main_container)
        self.notebook.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Create tabs
        self.create_tabs()
    
    def create_tabs(self):
        """সকল ট্যাব তৈরি করুন"""
        # Create tab frames
        self.tab1 = tk.Frame(self.notebook)
        self.tab2 = tk.Frame(self.notebook)
        self.tab3 = tk.Frame(self.notebook)
        self.tab4 = tk.Frame(self.notebook)
        self.tab5 = tk.Frame(self.notebook)  # Photos tab
        self.tab6 = tk.Frame(self.notebook)  # Notices tab
        
        # Add tabs to notebook
        self.notebook.add(self.tab1, text="📝 সদস্য রেজিস্ট্রেশন")
        self.notebook.add(self.tab2, text="👥 সদস্য তালিকা")
        self.notebook.add(self.tab3, text="📸 সদস্যের ছবি")
        self.notebook.add(self.tab4, text="📢 নোটিশ/বিজ্ঞপ্তি")
        self.notebook.add(self.tab5, text="📅 ইভেন্ট")
        self.notebook.add(self.tab6, text="⚙️ সেটিংস")
        
        # Initialize tabs
        self.registration_tab = RegistrationTab(self.tab1, self.db)
        self.members_tab = MembersTab(self.tab2, self.db)
        self.photos_tab = PhotosTab(self.tab3, self.db)
        self.notices_tab = NoticesTab(self.tab4, self.db)
        self.events_tab = EventsTab(self.tab5, self.db)
        self.settings_tab = SettingsTab(self.tab6, self.db)
    
    def on_closing(self):
        """উইন্ডো ক্লোজ করার সময়"""
        self.db.close()
        self.root.destroy()

def main():
    root = tk.Tk()
    app = VeteranApp(root)
    
    # Center the window
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()

if __name__ == "__main__":
    main()