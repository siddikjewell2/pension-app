# settings.py
import tkinter as tk
from tkinter import messagebox
import shutil
from datetime import datetime

class SettingsTab:
    def __init__(self, parent, db_manager):
        self.parent = parent
        self.db = db_manager
        
        # Create the settings tab
        self.create_settings_tab()
    
    def create_settings_tab(self):
        """সেটিংস ট্যাব তৈরি করুন"""
        settings_frame = tk.Frame(self.parent, padx=20, pady=20)
        settings_frame.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(settings_frame, 
                text="অ্যাপ সেটিংস", 
                font=("Arial", 18, "bold")).pack(pady=20)
        
        # Database info
        info_frame = tk.LabelFrame(settings_frame, text="ডাটাবেস তথ্য", padx=20, pady=20)
        info_frame.pack(fill=tk.X, pady=10)
        
        # Get counts
        member_count = self.db.get_member_count()
        event_count = self.db.get_event_count()
        
        info_text = f"""
মোট সদস্য: {member_count} জন
মোট ইভেন্ট: {event_count} টি
ডাটাবেস: veteran_data.db
        """
        
        tk.Label(info_frame, text=info_text, font=("Arial", 11), justify=tk.LEFT).pack()
        
        # Backup buttons
        backup_frame = tk.LabelFrame(settings_frame, text="ব্যাকআপ ও রিস্টোর", padx=20, pady=20)
        backup_frame.pack(fill=tk.X, pady=10)
        
        tk.Button(backup_frame, text="ডাটাবেস ব্যাকআপ", 
                 font=("Arial", 11),
                 bg="#f39c12",
                 fg="white",
                 command=self.backup_database).pack(pady=5)
        
        # About
        about_frame = tk.LabelFrame(settings_frame, text="অ্যাপ সম্পর্কে", padx=20, pady=20)
        about_frame.pack(fill=tk.X, pady=10)
        
        about_text = """
অবসরপ্রাপ্ত সেনা সদস্য কমিউনিটি অ্যাপ
ভার্সন: 1.0.0

উদ্দেশ্য: অবসরপ্রাপ্ত সেনা সদস্যদের মধ্যে 
যোগাযোগ ও সম্প্রীতি বাড়ানো।

বৈশিষ্ট্য:
• সদস্য রেজিস্ট্রেশন
• সদস্য তালিকা ব্যবস্থাপনা
• ইভেন্ট তৈরি ও ব্যবস্থাপনা
• তথ্য অনুসন্ধান
• ডাটা এক্সপোর্ট

লাইসেন্স: মুক্ত সফটওয়্যার
        """
        
        tk.Label(about_frame, text=about_text, font=("Arial", 11), justify=tk.LEFT).pack()
    
    def backup_database(self):
        """ডাটাবেস ব্যাকআপ করুন"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_file = f"veteran_backup_{timestamp}.db"
            
            shutil.copy2('veteran_data.db', backup_file)
            messagebox.showinfo("সফল", f"ব্যাকআপ তৈরি হয়েছে: {backup_file}")
            
        except Exception as e:
            messagebox.showerror("ত্রুটি", f"ব্যাকআপ করতে সমস্যা: {str(e)}")