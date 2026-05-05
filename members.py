# members.py - ঠিক করা ভার্সন
import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
import csv
import codecs

class MembersTab:
    def __init__(self, parent, db_manager):
        self.parent = parent
        self.db = db_manager
        
        # Create the members tab
        self.create_members_tab()
    
    def create_members_tab(self):
        """সদস্য তালিকা ট্যাব তৈরি করুন"""
        # Search frame
        search_frame = tk.Frame(self.parent)
        search_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(search_frame, text="খুঁজুন:", font=("Times New Roman", 12)).pack(side=tk.LEFT, padx=5)
        self.search_entry = tk.Entry(search_frame, font=("Times New Roman", 12), width=30)
        self.search_entry.pack(side=tk.LEFT, padx=5)
        
        tk.Button(search_frame, text="খুঁজুন", 
                 font=("Times New Roman", 11),
                 bg="#3498db",
                 fg="white",
                 command=self.search_members).pack(side=tk.LEFT, padx=5)
        
        tk.Button(search_frame, text="সব দেখুন", 
                 font=("Times New Roman", 11),
                 bg="#2ecc71",
                 fg="white",
                 command=self.show_all_members).pack(side=tk.LEFT, padx=5)
        
        # Treeview for members list
        tree_frame = tk.Frame(self.parent)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Create scrollbars
        tree_scroll_y = tk.Scrollbar(tree_frame)
        tree_scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        tree_scroll_x = tk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
        tree_scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Create treeview with ALL columns
        self.member_tree = ttk.Treeview(
            tree_frame, 
            columns=("ID", "নাম", "পদবী", "কোর", "সেনা নম্বর", "ব্যাচ", "রেজিমেন্ট", "মোবাইল", "ইমেইল"),
            show="headings",  # এই লাইন যোগ করুন
            yscrollcommand=tree_scroll_y.set,
            xscrollcommand=tree_scroll_x.set,
            selectmode="extended"
        )
        self.member_tree.pack(fill=tk.BOTH, expand=True)
        
        tree_scroll_y.config(command=self.member_tree.yview)
        tree_scroll_x.config(command=self.member_tree.xview)
        
        # Define ALL column widths
        column_widths = {
            "ID": 50,
            "নাম": 150,
            "পদবী": 120,
            "কোর": 150,
            "সেনা নম্বর": 120,
            "ব্যাচ": 80,
            "রেজিমেন্ট": 120,
            "মোবাইল": 120,
            "ইমেইল": 180
        }
        
        # Configure columns
        for col, width in column_widths.items():
            self.member_tree.column(col, width=width, anchor=tk.CENTER)
        
        # Create headings for ALL columns
        column_headings = {
            "ID": "ID",
            "নাম": "নাম",
            "পদবী": "পদবী",
            "কোর": "কোর",
            "সেনা নম্বর": "সেনা নম্বর",
            "ব্যাচ": "ব্যাচ",
            "রেজিমেন্ট": "রেজিমেন্ট",
            "মোবাইল": "মোবাইল",
            "ইমেইল": "ইমেইল"
        }
        
        for col, heading in column_headings.items():
            self.member_tree.heading(col, text=heading)
        
        # Load initial data
        self.show_all_members()
        
        # Action buttons
        action_frame = tk.Frame(self.parent)
        action_frame.pack(pady=10)
        
        tk.Button(action_frame, text="বিস্তারিত দেখুন", 
                 font=("Times New Roman", 11),
                 bg="#9b59b6",
                 fg="white",
                 command=self.view_member_details).pack(side=tk.LEFT, padx=5)
        
        tk.Button(action_frame, text="এডিট করুন", 
                 font=("Times New Roman", 11),
                 bg="#f39c12",
                 fg="white",
                 command=self.edit_member).pack(side=tk.LEFT, padx=5)
        
        tk.Button(action_frame, text="মুছে ফেলুন", 
                 font=("Times New Roman", 11),
                 bg="#e74c3c",
                 fg="white",
                 command=self.delete_member).pack(side=tk.LEFT, padx=5)
        
        tk.Button(action_frame, text="এক্সপোর্ট করুন", 
                 font=("Times New Roman", 11),
                 bg="#34495e",
                 fg="white",
                 command=self.export_members).pack(side=tk.LEFT, padx=5)
    
    def show_all_members(self):
        """সকল সদস্য দেখান"""
        # Clear existing items
        for item in self.member_tree.get_children():
            self.member_tree.delete(item)
        
        # Fetch all members
        members = self.db.get_all_members()
        
        # Insert into treeview
        for member in members:
            self.member_tree.insert("", tk.END, values=member)
    
    def search_members(self):
        """সদস্য খুঁজুন"""
        query = self.search_entry.get().strip()
        
        # Clear existing items
        for item in self.member_tree.get_children():
            self.member_tree.delete(item)
        
        if query:
            # Search in database
            members = self.db.search_members(query)
        else:
            members = self.db.get_all_members()
        
        # Insert into treeview
        for member in members:
            self.member_tree.insert("", tk.END, values=member)
    
    def view_member_details(self):
        """সদস্য বিস্তারিত দেখুন"""
        selected = self.member_tree.selection()
        if not selected:
            messagebox.showwarning("সতর্কতা", "দয়া করে একটি রেকর্ড নির্বাচন করুন")
            return
        
        item = self.member_tree.item(selected[0])
        member_id = item['values'][0]
        
        # Fetch complete member details
        member = self.db.get_member_details(member_id)
        
        if member:
            # Format retirement date
            retirement_date = member[7] if member[7] else "নির্ধারিত হয়নি"
            
            # Format address
            address = member[10] if member[10] else "নির্ধারিত হয়নি"
            
            # Format created date
            created_date = member[11] if member[11] else "নির্ধারিত হয়নি"
            
            details = f"""
সদস্য বিস্তারিত:

আইডি: {member[0]}
নাম: {member[1]}
পদবী: {member[2]}
কোর: {member[3]}
সেনা নম্বর: {member[4]}
ব্যাচ: {member[5]}
রেজিমেন্ট: {member[6]}
অবসর তারিখ: {retirement_date}
মোবাইল: {member[8]}
ইমেইল: {member[9]}
ঠিকানা: {address}
নিবন্ধনের তারিখ: {created_date}
            """
            
            # Create details window
            details_window = tk.Toplevel(self.parent)
            details_window.title(f"বিস্তারিত - {member[1]}")
            details_window.geometry("600x500")
            
            text_widget = scrolledtext.ScrolledText(details_window,
                                                   font=("Times New Roman", 11),
                                                   wrap=tk.WORD,
                                                   width=70,
                                                   height=25)
            text_widget.insert(tk.INSERT, details)
            text_widget.configure(state='disabled')
            text_widget.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
    
    def edit_member(self):
        """সদস্য তথ্য এডিট করুন"""
        selected = self.member_tree.selection()
        if not selected:
            messagebox.showwarning("সতর্কতা", "দয়া করে একটি রেকর্ড নির্বাচন করুন")
            return
        
        item = self.member_tree.item(selected[0])
        member_id = item['values'][0]
        member_name = item['values'][1]
        
        messagebox.showinfo("ইনফো", f"এডিট মোড: সদস্য {member_name} (ID: {member_id})\n\nএই ফিচারটি পরবর্তীতে যোগ করা হবে")
    
    def delete_member(self):
        """সদস্য মুছে ফেলুন"""
        selected = self.member_tree.selection()
        if not selected:
            messagebox.showwarning("সতর্কতা", "দয়া করে একটি রেকর্ড নির্বাচন করুন")
            return
        
        item = self.member_tree.item(selected[0])
        member_id = item['values'][0]
        member_name = item['values'][1]
        
        confirm = messagebox.askyesno("নিশ্চিত করুন", 
                                     f"আপনি কি নিশ্চিত যে আপনি {member_name} কে মুছে ফেলতে চান?\n\nএই কাজটি পূর্বাবস্থায় ফেরানো যাবে না।")
        
        if confirm:
            success, message = self.db.delete_member(member_id)
            if success:
                messagebox.showinfo("সফল", message)
                self.show_all_members()  # তালিকা রিফ্রেশ করুন
            else:
                messagebox.showerror("ত্রুটি", message)
    
    def export_members(self):
        """সদস্য তালিকা এক্সপোর্ট করুন (UTF-8 BOM সহ)"""
        try:
            # Save file dialog
            file_path = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[
                    ("CSV files (UTF-8)", "*.csv"),
                    ("Excel files", "*.xlsx"),
                    ("Text files", "*.txt"),
                    ("All files", "*.*")
                ],
                title="সদস্য তালিকা সংরক্ষণ করুন"
            )
            
            if not file_path:  # User cancelled
                return
            
            # Fetch all members
            members = self.db.get_all_members()
            
            if not members:
                messagebox.showwarning("সতর্কতা", "এক্সপোর্ট করার জন্য কোনো সদস্য নেই!")
                return
            
            # Prepare headers
            headers = ["ID", "নাম", "পদবী", "কোর", "সেনা নম্বর", "ব্যাচ", "রেজিমেন্ট", "মোবাইল", "ইমেইল"]
            
            # Write to CSV file with UTF-8 BOM encoding
            with codecs.open(file_path, 'w', encoding='utf-8-sig') as file:
                # Write headers
                file.write(','.join(headers) + '\n')
                
                # Write data rows
                for member in members:
                    # Ensure all values are strings and handle commas
                    row_data = []
                    for value in member:
                        if value is None:
                            row_data.append('')
                        else:
                            # Escape commas and quotes in CSV
                            str_value = str(value)
                            if ',' in str_value or '"' in str_value:
                                str_value = f'"{str_value.replace("\"", "\"\"")}"'
                            row_data.append(str_value)
                    
                    file.write(','.join(row_data) + '\n')
            
            messagebox.showinfo("সফল", 
                              f"সদস্য তালিকা সফলভাবে এক্সপোর্ট করা হয়েছে!\n\n"
                              f"ফাইল: {file_path}\n"
                              f"মোট রেকর্ড: {len(members)}\n"
                              f"এনকোডিং: UTF-8 with BOM")
            
        except PermissionError:
            messagebox.showerror("ত্রুটি", 
                               "ফাইল সংরক্ষণ করতে পারছি না।\n"
                               "ফাইলটি অন্য প্রোগ্রামে খোলা থাকতে পারে বা Write Permission নেই।")
        except Exception as e:
            messagebox.showerror("ত্রুটি", f"এক্সপোর্ট করতে সমস্যা:\n{str(e)}")