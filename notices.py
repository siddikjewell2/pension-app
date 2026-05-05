# notices.py - নোটিশ/বিজ্ঞপ্তি ম্যানেজমেন্ট
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import sqlite3
import os
import shutil
from datetime import datetime
import webbrowser

class NoticesTab:
    def __init__(self, parent, db_manager):
        self.parent = parent
        self.db = db_manager
        self.notices_dir = "notices"
        self.create_notices_directory()
        
        # Create the notices tab
        self.create_notices_tab()
    
    def create_notices_directory(self):
        """নোটিশ ডিরেক্টরি তৈরি করুন"""
        if not os.path.exists(self.notices_dir):
            os.makedirs(self.notices_dir)
    
    def create_notices_tab(self):
        """নোটিশ ম্যানেজমেন্ট ট্যাব তৈরি করুন"""
        # Main container
        main_frame = tk.Frame(self.parent)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Left panel - Create new notice
        left_panel = tk.LabelFrame(main_frame, text="নতুন নোটিশ তৈরি করুন", 
                                  font=("Times New Roman", 12, "bold"),
                                  padx=15, pady=15)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 10))
        
        # Notice title
        tk.Label(left_panel, text="নোটিশ শিরোনাম*:", 
                font=("Times New Roman", 11)).grid(row=0, column=0, sticky='w', pady=10)
        self.notice_title = tk.Entry(left_panel, font=("Times New Roman", 11), width=30)
        self.notice_title.grid(row=0, column=1, pady=10, padx=10)
        
        # Notice date
        tk.Label(left_panel, text="তারিখ*:", 
                font=("Times New Roman", 11)).grid(row=1, column=0, sticky='w', pady=10)
        self.notice_date = tk.Entry(left_panel, font=("Times New Roman", 11), width=30)
        self.notice_date.insert(0, datetime.now().strftime("%d/%m/%Y"))
        self.notice_date.grid(row=1, column=1, pady=10, padx=10)
        
        # Notice category
        tk.Label(left_panel, text="বিভাগ:", 
                font=("Times New Roman", 11)).grid(row=2, column=0, sticky='w', pady=10)
        self.notice_category = ttk.Combobox(left_panel, 
                                          values=["সাধারণ", "জরুরী", "সম্মেলন", "উপলক্ষ", "অন্যান্য"],
                                          font=("Times New Roman", 11), 
                                          width=28,
                                          state="readonly")
        self.notice_category.set("সাধারণ")
        self.notice_category.grid(row=2, column=1, pady=10, padx=10)
        
        # Notice description
        tk.Label(left_panel, text="বর্ণনা:", 
                font=("Times New Roman", 11)).grid(row=3, column=0, sticky='w', pady=10)
        self.notice_desc = scrolledtext.ScrolledText(left_panel, 
                                                    font=("Times New Roman", 11),
                                                    width=30, 
                                                    height=6)
        self.notice_desc.grid(row=3, column=1, pady=10, padx=10)
        
        # File attachment
        tk.Label(left_panel, text="ফাইল সংযুক্তি:", 
                font=("Times New Roman", 11)).grid(row=4, column=0, sticky='w', pady=10)
        
        file_frame = tk.Frame(left_panel)
        file_frame.grid(row=4, column=1, pady=10, padx=10, sticky='w')
        
        self.file_status = tk.Label(file_frame, text="কোনো ফাইল নির্বাচন করা হয়নি", 
                                   font=("Times New Roman", 10), fg="gray")
        self.file_status.pack(anchor='w')
        
        tk.Button(file_frame, text="ফাইল নির্বাচন করুন", 
                 font=("Times New Roman", 10),
                 bg="#3498db",
                 fg="white",
                 command=self.select_file).pack(pady=5)
        
        # Buttons
        button_frame = tk.Frame(left_panel)
        button_frame.grid(row=5, column=0, columnspan=2, pady=20)
        
        tk.Button(button_frame, text="নোটিশ সংরক্ষণ করুন", 
                 font=("Times New Roman", 11, "bold"),
                 bg="#27ae60",
                 fg="white",
                 padx=20,
                 command=self.save_notice).pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="ফর্ম রিসেট করুন", 
                 font=("Times New Roman", 11),
                 bg="#f39c12",
                 fg="white",
                 padx=20,
                 command=self.reset_form).pack(side=tk.LEFT, padx=5)
        
        # Selected file path
        self.selected_file_path = None
        
        # Right panel - Notices list
        right_panel = tk.LabelFrame(main_frame, text="নোটিশ তালিকা", 
                                   font=("Times New Roman", 12, "bold"),
                                   padx=15, pady=15)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Search frame
        search_frame = tk.Frame(right_panel)
        search_frame.pack(fill=tk.X, pady=(0, 10))
        
        tk.Label(search_frame, text="খুঁজুন:", 
                font=("Times New Roman", 11)).pack(side=tk.LEFT)
        self.notice_search = tk.Entry(search_frame, font=("Times New Roman", 11), width=25)
        self.notice_search.pack(side=tk.LEFT, padx=5)
        
        tk.Button(search_frame, text="খুঁজুন", 
                 font=("Times New Roman", 10),
                 bg="#3498db",
                 fg="white",
                 command=self.search_notices).pack(side=tk.LEFT, padx=5)
        
        # Treeview for notices
        tree_frame = tk.Frame(right_panel)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        
        # Create scrollbars
        tree_scroll_y = tk.Scrollbar(tree_frame)
        tree_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree_scroll_x = tk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        tree_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Create treeview
        self.notice_tree = ttk.Treeview(
            tree_frame, 
            columns=("ID", "শিরোনাম", "তারিখ", "বিভাগ", "ফাইল"),
            show="headings",
            yscrollcommand=tree_scroll_y.set,
            xscrollcommand=tree_scroll_x.set,
            selectmode="extended"
        )
        self.notice_tree.pack(fill=tk.BOTH, expand=True)
        
        tree_scroll_y.config(command=self.notice_tree.yview)
        tree_scroll_x.config(command=self.notice_tree.xview)
        
        # Configure columns
        column_widths = {
            "ID": 50,
            "শিরোনাম": 200,
            "তারিখ": 100,
            "বিভাগ": 100,
            "ফাইল": 150
        }
        
        for col, width in column_widths.items():
            self.notice_tree.column(col, width=width, anchor=tk.CENTER)
        
        # Create headings
        column_headings = {
            "ID": "ID",
            "শিরোনাম": "শিরোনাম",
            "তারিখ": "তারিখ",
            "বিভাগ": "বিভাগ",
            "ফাইল": "ফাইল"
        }
        
        for col, heading in column_headings.items():
            self.notice_tree.heading(col, text=heading)
        
        # Action buttons
        action_frame = tk.Frame(right_panel)
        action_frame.pack(pady=10)
        
        tk.Button(action_frame, text="বিস্তারিত দেখুন", 
                 font=("Times New Roman", 11),
                 bg="#9b59b6",
                 fg="white",
                 command=self.view_notice_details).pack(side=tk.LEFT, padx=5)
        
        tk.Button(action_frame, text="ফাইল ওপেন করুন", 
                 font=("Times New Roman", 11),
                 bg="#3498db",
                 fg="white",
                 command=self.open_attachment).pack(side=tk.LEFT, padx=5)
        
        tk.Button(action_frame, text="মুছে ফেলুন", 
                 font=("Times New Roman", 11),
                 bg="#e74c3c",
                 fg="white",
                 command=self.delete_notice).pack(side=tk.LEFT, padx=5)
        
        # Create notices table in database
        self.create_notices_table()
        
        # Load existing notices
        self.load_notices()
    
    def create_notices_table(self):
        """নোটিশ টেবিল তৈরি করুন"""
        try:
            conn = sqlite3.connect('veteran_data.db')
            cursor = conn.cursor()
            
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS notices (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    notice_date TEXT NOT NULL,
                    category TEXT,
                    description TEXT,
                    file_name TEXT,
                    file_path TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            conn.commit()
            conn.close()
            
        except Exception as e:
            print(f"Error creating notices table: {e}")
    
    def select_file(self):
        """ফাইল নির্বাচন করুন"""
        filetypes = [
            ("PDF files", "*.pdf"),
            ("Image files", "*.jpg *.jpeg *.png *.bmp"),
            ("Word files", "*.doc *.docx"),
            ("Excel files", "*.xls *.xlsx"),
            ("All files", "*.*")
        ]
        
        file_path = filedialog.askopenfilename(
            title="ফাইল নির্বাচন করুন",
            filetypes=filetypes
        )
        
        if file_path:
            self.selected_file_path = file_path
            file_name = os.path.basename(file_path)
            self.file_status.config(text=f"নির্বাচিত: {file_name}", fg="green")
        else:
            self.selected_file_path = None
            self.file_status.config(text="কোনো ফাইল নির্বাচন করা হয়নি", fg="gray")
    
    def save_notice(self):
        """নোটিশ সংরক্ষণ করুন"""
        # Get form data
        title = self.notice_title.get().strip()
        notice_date = self.notice_date.get().strip()
        category = self.notice_category.get()
        description = self.notice_desc.get("1.0", tk.END).strip()
        
        # Validate
        if not title or not notice_date:
            messagebox.showwarning("সতর্কতা", "শিরোনাম এবং তারিখ আবশ্যক!")
            return
        
        try:
            # Prepare file data
            file_name = None
            file_path_in_db = None
            
            if self.selected_file_path:
                # Generate unique filename
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                file_ext = os.path.splitext(self.selected_file_path)[1]
                file_name = f"notice_{timestamp}{file_ext}"
                
                # Copy file to notices directory
                dest_path = os.path.join(self.notices_dir, file_name)
                shutil.copy2(self.selected_file_path, dest_path)
                file_path_in_db = dest_path
            
            # Save to database
            conn = sqlite3.connect('veteran_data.db')
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO notices (title, notice_date, category, description, file_name, file_path)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (title, notice_date, category, description, file_name, file_path_in_db))
            
            conn.commit()
            conn.close()
            
            messagebox.showinfo("সফল", "নোটিশ সংরক্ষিত হয়েছে!")
            
            # Reset form and refresh list
            self.reset_form()
            self.load_notices()
            
        except Exception as e:
            messagebox.showerror("ত্রুটি", f"নোটিশ সংরক্ষণ করতে সমস্যা: {str(e)}")
    
    def reset_form(self):
        """ফর্ম রিসেট করুন"""
        self.notice_title.delete(0, tk.END)
        self.notice_date.delete(0, tk.END)
        self.notice_date.insert(0, datetime.now().strftime("%d/%m/%Y"))
        self.notice_category.set("সাধারণ")
        self.notice_desc.delete("1.0", tk.END)
        self.selected_file_path = None
        self.file_status.config(text="কোনো ফাইল নির্বাচন করা হয়নি", fg="gray")
    
    def load_notices(self):
        """নোটিশ লোড করুন"""
        try:
            # Clear treeview
            for item in self.notice_tree.get_children():
                self.notice_tree.delete(item)
            
            # Load from database
            conn = sqlite3.connect('veteran_data.db')
            cursor = conn.cursor()
            
            cursor.execute("SELECT id, title, notice_date, category, file_name FROM notices ORDER BY notice_date DESC")
            notices = cursor.fetchall()
            
            conn.close()
            
            # Insert into treeview
            for notice in notices:
                file_name = notice[4] if notice[4] else "সংযুক্তি নেই"
                self.notice_tree.insert("", tk.END, values=notice[:4] + (file_name,))
                
        except Exception as e:
            print(f"Error loading notices: {e}")
    
    def search_notices(self):
        """নোটিশ খুঁজুন"""
        query = self.notice_search.get().strip()
        
        # Clear treeview
        for item in self.notice_tree.get_children():
            self.notice_tree.delete(item)
        
        try:
            conn = sqlite3.connect('veteran_data.db')
            cursor = conn.cursor()
            
            if query:
                search_pattern = f"%{query}%"
                cursor.execute('''
                    SELECT id, title, notice_date, category, file_name 
                    FROM notices 
                    WHERE title LIKE ? OR category LIKE ? OR description LIKE ?
                    ORDER BY notice_date DESC
                ''', (search_pattern, search_pattern, search_pattern))
            else:
                cursor.execute("SELECT id, title, notice_date, category, file_name FROM notices ORDER BY notice_date DESC")
            
            notices = cursor.fetchall()
            conn.close()
            
            # Insert into treeview
            for notice in notices:
                file_name = notice[4] if notice[4] else "সংযুক্তি নেই"
                self.notice_tree.insert("", tk.END, values=notice[:4] + (file_name,))
                
        except Exception as e:
            print(f"Error searching notices: {e}")
    
    def view_notice_details(self):
        """নোটিশ বিস্তারিত দেখুন"""
        selected = self.notice_tree.selection()
        if not selected:
            messagebox.showwarning("সতর্কতা", "দয়া করে একটি নোটিশ নির্বাচন করুন")
            return
        
        item = self.notice_tree.item(selected[0])
        notice_id = item['values'][0]
        
        try:
            conn = sqlite3.connect('veteran_data.db')
            cursor = conn.cursor()
            
            cursor.execute("SELECT * FROM notices WHERE id = ?", (notice_id,))
            notice = cursor.fetchone()
            
            conn.close()
            
            if notice:
                # Create details window
                details_window = tk.Toplevel(self.parent)
                details_window.title(f"নোটিশ বিস্তারিত - {notice[1]}")
                details_window.geometry("600x500")
                
                details_text = f"""
নোটিশ বিস্তারিত:

আইডি: {notice[0]}
শিরোনাম: {notice[1]}
তারিখ: {notice[2]}
বিভাগ: {notice[3]}
প্রকাশের তারিখ: {notice[7]}

বর্ণনা:
{notice[4]}

ফাইল: {notice[5] if notice[5] else "কোনো ফাইল সংযুক্ত নেই"}
                """
                
                text_widget = scrolledtext.ScrolledText(details_window,
                                                       font=("Times New Roman", 11),
                                                       wrap=tk.WORD,
                                                       width=70,
                                                       height=25)
                text_widget.insert(tk.INSERT, details_text)
                text_widget.configure(state='disabled')
                text_widget.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
                
        except Exception as e:
            messagebox.showerror("ত্রুটি", f"নোটিশ বিস্তারিত দেখাতে সমস্যা: {str(e)}")
    
    def open_attachment(self):
        """সংযুক্ত ফাইল ওপেন করুন"""
        selected = self.notice_tree.selection()
        if not selected:
            messagebox.showwarning("সতর্কতা", "দয়া করে একটি নোটিশ নির্বাচন করুন")
            return
        
        item = self.notice_tree.item(selected[0])
        notice_id = item['values'][0]
        
        try:
            conn = sqlite3.connect('veteran_data.db')
            cursor = conn.cursor()
            
            cursor.execute("SELECT file_path FROM notices WHERE id = ?", (notice_id,))
            result = cursor.fetchone()
            
            conn.close()
            
            if result and result[0] and os.path.exists(result[0]):
                # Open file with default application
                os.startfile(result[0])
            else:
                messagebox.showinfo("ইনফো", "কোনো সংযুক্ত ফাইল নেই বা ফাইলটি পাওয়া যায়নি")
                
        except Exception as e:
            messagebox.showerror("ত্রুটি", f"ফাইল ওপেন করতে সমস্যা: {str(e)}")
    
    def delete_notice(self):
        """নোটিশ মুছে ফেলুন"""
        selected = self.notice_tree.selection()
        if not selected:
            messagebox.showwarning("সতর্কতা", "দয়া করে একটি নোটিশ নির্বাচন করুন")
            return
        
        item = self.notice_tree.item(selected[0])
        notice_id = item['values'][0]
        notice_title = item['values'][1]
        
        confirm = messagebox.askyesno("নিশ্চিত করুন", 
                                     f"আপনি কি নিশ্চিত যে আপনি '{notice_title}' নোটিশটি মুছে ফেলতে চান?\n\nসংযুক্ত ফাইলও মুছে যাবে।")
        
        if confirm:
            try:
                # First get file path
                conn = sqlite3.connect('veteran_data.db')
                cursor = conn.cursor()
                
                cursor.execute("SELECT file_path FROM notices WHERE id = ?", (notice_id,))
                result = cursor.fetchone()
                
                # Delete file if exists
                if result and result[0] and os.path.exists(result[0]):
                    os.remove(result[0])
                
                # Delete from database
                cursor.execute("DELETE FROM notices WHERE id = ?", (notice_id,))
                conn.commit()
                conn.close()
                
                messagebox.showinfo("সফল", "নোটিশ মুছে ফেলা হয়েছে!")
                
                # Refresh list
                self.load_notices()
                
            except Exception as e:
                messagebox.showerror("ত্রুটি", f"নোটিশ মুছতে সমস্যা: {str(e)}")