# registration.py - সম্পূর্ণ ঠিক করা সংস্করণ
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

class RegistrationTab:
    def __init__(self, parent, db_manager):
        self.parent = parent
        self.db = db_manager
        
        # Create the registration tab
        self.create_registration_tab()
    
    def create_registration_tab(self):
        """সদস্য রেজিস্ট্রেশন ট্যাব তৈরি করুন"""
        # Create a scrollable frame
        canvas = tk.Canvas(self.parent)
        scrollbar = tk.Scrollbar(self.parent, orient="vertical", command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas)
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        canvas.pack(side="left", fill="both", expand=True, padx=10, pady=10)
        scrollbar.pack(side="right", fill="y")
        
        # Registration form
        self.create_registration_form()
    
    def create_registration_form(self):
        """রেজিস্ট্রেশন ফর্ম তৈরি করুন"""
        form_frame = tk.LabelFrame(self.scrollable_frame, 
                                  text="সদস্য তথ্য এন্ট্রি", 
                                  font=("Times New Roman", 14, "bold"),
                                  padx=20, 
                                  pady=20)
        form_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Row 0: Name (নাম)
        tk.Label(form_frame, text="পূর্ণ নাম*:", 
                font=("Times New Roman", 12)).grid(row=0, column=0, sticky='w', pady=10, padx=10)
        self.name_entry = tk.Entry(form_frame, font=("Times New Roman", 12), width=40)
        self.name_entry.grid(row=0, column=1, pady=10, padx=10)
        
        # Row 1: Rank (পদবী)
        tk.Label(form_frame, text="পদবী*:", 
                font=("Times New Roman", 12)).grid(row=1, column=0, sticky='w', pady=10, padx=10)
        self.rank_var = tk.StringVar()
        
        # পদবীর সম্পূর্ণ তালিকা
        rank_list = [
            # জেনারেল অফিসার
            "জেনারেল",
            "লেফটেন্যান্ট জেনারেল", 
            "মেজর জেনারেল",
            "ব্রিগেডিয়ার জেনারেল",
            
            # ফিল্ড অফিসার
            "কর্নেল",
            "লেফটেন্যান্ট কর্নেল", 
            "মেজর",
            
            # জুনিয়র অফিসার
            "ক্যাপ্টেন",
            "লেফটেন্যান্ট", 
            "সেকেন্ড লেফটেন্যান্ট",
            
            # ওয়ারেন্ট অফিসার
            "মাষ্টার ওয়ারেন্ট অফিসার",
            "সিনিয়র ওয়ারেন্ট অফিসার", 
            "ওয়ারেন্ট অফিসার",
            
            # জেসিও এবং এনসিও
            "সার্জেন্ট মেজর",
            "কোম্পানি সার্জেন্ট মেজর",
            "স্টাফ সার্জেন্ট",
            "সার্জেন্ট",
            
            # এনআরসি
            "কর্পোরাল",
            "ল্যান্স কর্পোরাল", 
            "সৈনিক",
            "রিক্রুট",
            
            # অনারারী পদবী
            "অনারারী লেফটেন্যান্ট",
            "অনারারী ক্যাপ্টেন", 
            
            # অন্যান্য
            "অন্যান্য"
        ]
        
        self.rank_combo = ttk.Combobox(form_frame, textvariable=self.rank_var, 
                                     values=rank_list,
                                     font=("Times New Roman", 12), width=38, state="readonly")
        self.rank_combo.grid(row=1, column=1, pady=10, padx=10)
        self.rank_combo.current(0)  # প্রথম আইটেম সিলেক্ট করুন
        
        # Row 2: Core (কোর)
        tk.Label(form_frame, text="কোর*:", 
                font=("Times New Roman", 12)).grid(row=2, column=0, sticky='w', pady=10, padx=10)
        self.core_var = tk.StringVar()
        
        # কোরের আপডেটেড তালিকা
        core_list = [
            "আর্মার্ড কোর",
            "রে‍জিমেন্ট অব আর্টিলারি",
            "ইস্ট বেঙ্গল রেজিমেন্ট", 
            "বাংলাদেশ ইনফ্যান্ট্রি রেজিমেন্ট",
            "প্যারা কমান্ডো",
            "এয়ার ডিফেন্স কোর",
            "কর্পস অব ইঞ্জিনিয়ার্স",
            "কর্পস অব সিগন্যালস",
            "মিলিটারি ইন্টেলিজেন্স",
            "মিলিটারি পুলিশ",
            "আর্মি সার্ভিস কোর",
            "অর্ডিন্যান্স কোর",
            "কর্পস অব ইলেকট্রিক্যাল অ্যান্ড মেকানিক্যাল ইঞ্জিনিয়ার্স (EME)",
            "আর্মি এডুকেশন কোর",
            "আর্মি মেডিকেল কোর",
            "আর্মি ডেন্টাল কোর",
            "আর্মি কর্পস অব ক্লার্কস",
            "রিমাউন্টস, ভেটেরিনারি অ্যান্ড ফার্মস কোর",
            "জাজ অ্যাডভোকেট জেনারেল'স ডিপার্টমেন্ট",
            "আর্মড ফোর্সেস নার্সিং সার্ভিসেস",
            "অন্যান্য"
        ]
        
        self.core_combo = ttk.Combobox(form_frame, textvariable=self.core_var,
                                     values=core_list,
                                     font=("Times New Roman", 12), width=38, state="readonly")
        self.core_combo.grid(row=2, column=1, pady=10, padx=10)
        self.core_combo.current(0)  # প্রথম আইটেম সিলেক্ট করুন
        
        # Core selection change event
        self.core_combo.bind('<<ComboboxSelected>>', self.on_core_selected)
        
        # Row 3: Army ID (সেনা নম্বর)
        tk.Label(form_frame, text="সেনা নম্বর*:", 
                font=("Times New Roman", 12)).grid(row=3, column=0, sticky='w', pady=10, padx=10)
        
        # Army ID এর জন্য ফ্রেম তৈরি
        army_id_frame = tk.Frame(form_frame)
        army_id_frame.grid(row=3, column=1, pady=10, padx=10, sticky='w')
        
        # Core prefix লেবেল
        self.core_prefix_label = tk.Label(army_id_frame, text="AC-", 
                                         font=("Times New Roman", 12, "bold"), fg="blue")
        self.core_prefix_label.pack(side=tk.LEFT)
        
        # Army ID entry
        self.army_id_entry = tk.Entry(army_id_frame, font=("Times New Roman", 12), width=30)
        self.army_id_entry.pack(side=tk.LEFT)
        
        # Army ID validation
        self.army_id_entry.bind('<KeyRelease>', self.validate_army_id)
        
        # Instruction label
        self.army_id_instruction = tk.Label(form_frame, text="সেনা নম্বর: AC-XXXX (শুধু সংখ্যা লিখুন)", 
                                           font=("Times New Roman", 10), fg="gray")
        self.army_id_instruction.grid(row=4, column=1, sticky='w', padx=10)
        
        # Row 5: Batch (ব্যাচ)
        tk.Label(form_frame, text="ব্যাচ:", 
                font=("Times New Roman", 12)).grid(row=5, column=0, sticky='w', pady=10, padx=10)
        self.batch_entry = tk.Entry(form_frame, font=("Times New Roman", 12), width=40)
        self.batch_entry.grid(row=5, column=1, pady=10, padx=10)
        
        # Row 6: Regiment (রেজিমেন্ট) - শুধুমাত্র Infantry কোরের জন্য
        self.regiment_label = tk.Label(form_frame, text="রেজিমেন্ট:", 
                                      font=("Times New Roman", 12))
        self.regiment_label.grid(row=6, column=0, sticky='w', pady=10, padx=10)
        
        self.regiment_var = tk.StringVar()
        self.regiment_combo = ttk.Combobox(form_frame, textvariable=self.regiment_var,
                                         values=["নির্বাচন করুন", "ইবিআর-১", "ইবিআর-২", "ইবিআর-৩", "ইবিআর-৪", "ইবিআর-৫", 
                                                 "ইবিআর-৬", "ইবিআর-৭", "ইবিআর-৮", "ইবিআর-৯", "ইবিআর-১০",
                                                 "বিআইআর-১", "বিআইআর-২", "বিআইআর-৩", "বিআইআর-৪", "বিআইআর-৫",
                                                 "বিআইআর-৬", "বিআইআর-৭", "বিআইআর-৮", "বিআইআর-৯", "বিআইআর-১০"],
                                         font=("Times New Roman", 12), width=38, state="readonly")
        self.regiment_combo.grid(row=6, column=1, pady=10, padx=10)
        self.regiment_combo.current(0)
        
        # Row 7: Retirement Date (অবসর তারিখ)
        tk.Label(form_frame, text="অবসর তারিখ:", 
                font=("Times New Roman", 12)).grid(row=7, column=0, sticky='w', pady=10, padx=10)
        self.retirement_entry = tk.Entry(form_frame, font=("Times New Roman", 12), width=40)
        self.retirement_entry.insert(0, "DD/MM/YYYY")
        self.retirement_entry.grid(row=7, column=1, pady=10, padx=10)
        
        # Row 8: Mobile (মোবাইল)
        tk.Label(form_frame, text="মোবাইল নম্বর*:", 
                font=("Times New Roman", 12)).grid(row=8, column=0, sticky='w', pady=10, padx=10)
        self.mobile_entry = tk.Entry(form_frame, font=("Times New Roman", 12), width=40)
        self.mobile_entry.grid(row=8, column=1, pady=10, padx=10)
        
        # Row 9: Email (ইমেইল)
        tk.Label(form_frame, text="ইমেইল:", 
                font=("Times New Roman", 12)).grid(row=9, column=0, sticky='w', pady=10, padx=10)
        self.email_entry = tk.Entry(form_frame, font=("Times New Roman", 12), width=40)
        self.email_entry.grid(row=9, column=1, pady=10, padx=10)
        
        # Row 10: Address (ঠিকানা)
        tk.Label(form_frame, text="বর্তমান ঠিকানা:", 
                font=("Times New Roman", 12)).grid(row=10, column=0, sticky='w', pady=10, padx=10)
        self.address_text = tk.Text(form_frame, font=("Times New Roman", 12), width=40, height=4)
        self.address_text.grid(row=10, column=1, pady=10, padx=10)
        
        # Buttons (বাটন)
        button_frame = tk.Frame(self.scrollable_frame)
        button_frame.pack(pady=20)
        
        save_btn = tk.Button(button_frame, text="সংরক্ষণ করুন", 
                           font=("Times New Roman", 12, "bold"),
                           bg="#27ae60",
                           fg="white",
                           padx=30,
                           pady=10,
                           command=self.save_member)
        save_btn.pack(side=tk.LEFT, padx=10)
        
        reset_btn = tk.Button(button_frame, text="রিসেট করুন", 
                            font=("Times New Roman", 12),
                            bg="#f39c12",
                            fg="white",
                            padx=30,
                            pady=10,
                            command=self.reset_form)
        reset_btn.pack(side=tk.LEFT, padx=10)
        
        # Status label
        self.status_label = tk.Label(self.scrollable_frame, text="", 
                                    font=("Times New Roman", 11), fg="green")
        self.status_label.pack(pady=10)
        
        # Initial regiment visibility update
        self.update_regiment_visibility()
    
    def on_core_selected(self, event=None):
        """কোর নির্বাচন হলে prefix আপডেট করুন এবং রেজিমেন্ট দৃশ্যমানতা আপডেট করুন"""
        self.update_core_prefix()
        self.update_regiment_visibility()
    
    def update_regiment_visibility(self):
        """রেজিমেন্ট ফিল্ড শুধুমাত্র Infantry কোরের জন্য দেখান"""
        selected_core = self.core_var.get()
        infantry_cores = ["ইস্ট বেঙ্গল রেজিমেন্ট", "বাংলাদেশ ইনফ্যান্ট্রি রেজিমেন্ট"]
        
        if selected_core in infantry_cores:
            # Show regiment field
            self.regiment_label.grid()
            self.regiment_combo.grid()
        else:
            # Hide regiment field
            self.regiment_label.grid_remove()
            self.regiment_combo.grid_remove()
            self.regiment_var.set("নির্বাচন করুন")
    
    def update_core_prefix(self):
        """কোরের prefix আপডেট করুন"""
        core = self.core_var.get()
        
        # কোরের prefix ম্যাপিং
        prefix_map = {
            "আর্মার্ড কোর": "AC",
            "রে‍জিমেন্ট অব আর্টিলারি": "RA", 
            "ইস্ট বেঙ্গল রেজিমেন্ট": "EBR",
            "বাংলাদেশ ইনফ্যান্ট্রি রেজিমেন্ট": "BIR",
            "প্যারা কমান্ডো": "PC",
            "এয়ার ডিফেন্স কোর": "ADC",
            "কর্পস অব ইঞ্জিনিয়ার্স": "CE",
            "কর্পস অব সিগন্যালস": "CS",
            "মিলিটারি ইন্টেলিজেন্স": "MI",
            "মিলিটারি পুলিশ": "MP",
            "আর্মি সার্ভিস কোর": "ASC",
            "অর্ডিন্যান্স কোর": "OC",
            "কর্পস অব ইলেকট্রিক্যাল অ্যান্ড মেকানিক্যাল ইঞ্জিনিয়ার্স (EME)": "EME",
            "আর্মি এডুকেশন কোর": "AEC",
            "আর্মি মেডিকেল কোর": "AMC",
            "আর্মি ডেন্টাল কোর": "ADC",
            "আর্মি কর্পস অব ক্লার্কস": "ACC",
            "রিমাউন্টস, ভেটেরিনারি অ্যান্ড ফার্মস কোর": "RVFC",
            "জাজ অ্যাডভোকেট জেনারেল'স ডিপার্টমেন্ট": "JAG",
            "আর্মড ফোর্সেস নার্সিং সার্ভিসেস": "AFNS",
            "অন্যান্য": "OTH"
        }
        
        prefix = prefix_map.get(core, "AC")
        self.core_prefix_label.config(text=f"{prefix}-")
        self.army_id_instruction.config(text=f"সেনা নম্বর: {prefix}-XXXX (শুধু সংখ্যা লিখুন)")
    
    def validate_army_id(self, event=None):
        """সেনা নম্বর ভ্যালিডেশন"""
        current_text = self.army_id_entry.get()
        
        # শুধু সংখ্যা গ্রহণ করুন
        if not current_text.isdigit():
            # সংখ্যা ছাড়া অন্য কিছু মুছে ফেলুন
            new_text = ''.join(filter(str.isdigit, current_text))
            self.army_id_entry.delete(0, tk.END)
            self.army_id_entry.insert(0, new_text)
        
        # ৬ সংখ্যার বেশি হতে দেবেন না
        if len(current_text) > 6:
            self.army_id_entry.delete(6, tk.END)
    
    def get_full_army_id(self):
        """পূর্ণ সেনা নম্বর পান"""
        core = self.core_var.get()
        army_id_num = self.army_id_entry.get().strip()
        
        if not army_id_num:
            return ""
        
        prefix_map = {
            "আর্মার্ড কোর": "AC",
            "রে‍জিমেন্ট অব আর্টিলারি": "RA", 
            "ইস্ট বেঙ্গল রেজিমেন্ট": "EBR",
            "বাংলাদেশ ইনফ্যান্ট্রি রেজিমেন্ট": "BIR",
            "প্যারা কমান্ডো": "PC",
            "এয়ার ডিফেন্স কোর": "ADC",
            "কর্পস অব ইঞ্জিনিয়ার্স": "CE",
            "কর্পস অব সিগন্যালস": "CS",
            "মিলিটারি ইন্টেলিজেন্স": "MI",
            "মিলিটারি পুলিশ": "MP",
            "আর্মি সার্ভিস কোর": "ASC",
            "অর্ডিন্যান্স কোর": "OC",
            "কর্পস অব ইলেকট্রিক্যাল অ্যান্ড মেকানিক্যাল ইঞ্জিনিয়ার্স (EME)": "EME",
            "আর্মি এডুকেশন কোর": "AEC",
            "আর্মি মেডিকেল কোর": "AMC",
            "আর্মি ডেন্টাল কোর": "ADC",
            "আর্মি কর্পস অব ক্লার্কস": "ACC",
            "রিমাউন্টস, ভেটেরিনারি অ্যান্ড ফার্মস কোর": "RVFC",
            "জাজ অ্যাডভোকেট জেনারেল'স ডিপার্টমেন্ট": "JAG",
            "আর্মড ফোর্সেস নার্সিং সার্ভিসেস": "AFNS",
            "অন্যান্য": "OTH"
        }
        
        prefix = prefix_map.get(core, "AC")
        
        # সংখ্যাটিকে ৬ ডিজিটে প্যাড করুন
        padded_id = army_id_num.zfill(6)
        
        return f"{prefix}-{padded_id}"
    
    def save_member(self):
        """সদস্য সংরক্ষণ করুন"""
        # Get data from form
        name = self.name_entry.get().strip()
        rank = self.rank_var.get()
        core = self.core_var.get()
        army_id_num = self.army_id_entry.get().strip()
        batch = self.batch_entry.get().strip()
        regiment = self.regiment_var.get() if self.regiment_var.get() != "নির্বাচন করুন" else ""
        retirement_date = self.retirement_entry.get().strip()
        mobile = self.mobile_entry.get().strip()
        email = self.email_entry.get().strip()
        address = self.address_text.get("1.0", tk.END).strip()
        
        # Validate required fields
        if not name:
            messagebox.showwarning("সতর্কতা", "নাম আবশ্যক!")
            self.name_entry.focus()
            return
        
        if not rank:
            messagebox.showwarning("সতর্কতা", "পদবী আবশ্যক!")
            self.rank_combo.focus()
            return
        
        if not core:
            messagebox.showwarning("সতর্কতা", "কোর আবশ্যক!")
            self.core_combo.focus()
            return
        
        if not army_id_num:
            messagebox.showwarning("সতর্কতা", "সেনা নম্বর আবশ্যক!")
            self.army_id_entry.focus()
            return
        
        if not mobile:
            messagebox.showwarning("সতর্কতা", "মোবাইল নম্বর আবশ্যক!")
            self.mobile_entry.focus()
            return
        
        # Get full army ID
        full_army_id = self.get_full_army_id()
        
        # Prepare data tuple
        member_data = (name, rank, core, full_army_id, batch, regiment, retirement_date, mobile, email, address)
        
        # Save to database
        success, message = self.db.add_member(member_data)
        
        if success:
            messagebox.showinfo("সফল", message)
            self.reset_form()
            self.status_label.config(text=f"শেষ সংরক্ষণ: {datetime.now().strftime('%H:%M:%S')}")
        else:
            messagebox.showerror("ত্রুটি", message)
    
    def reset_form(self):
        """ফর্ম রিসেট করুন"""
        self.name_entry.delete(0, tk.END)
        self.rank_var.set("জেনারেল")
        self.rank_combo.current(0)
        self.core_var.set("আর্মার্ড কোর")
        self.core_combo.current(0)
        self.army_id_entry.delete(0, tk.END)
        self.batch_entry.delete(0, tk.END)
        self.regiment_var.set("নির্বাচন করুন")
        self.regiment_combo.current(0)
        self.retirement_entry.delete(0, tk.END)
        self.retirement_entry.insert(0, "DD/MM/YYYY")
        self.mobile_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.address_text.delete("1.0", tk.END)
        self.update_core_prefix()
        self.update_regiment_visibility()