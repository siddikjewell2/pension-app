# photos.py - সদস্যের ছবি ম্যানেজমেন্ট
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk
import sqlite3
import os
import shutil
from datetime import datetime

class PhotosTab:
    def __init__(self, parent, db_manager):
        self.parent = parent
        self.db = db_manager
        self.photos_dir = "member_photos"
        self.create_photos_directory()
        
        # Create the photos tab
        self.create_photos_tab()
    
    def create_photos_directory(self):
        """ছবির ডিরেক্টরি তৈরি করুন"""
        if not os.path.exists(self.photos_dir):
            os.makedirs(self.photos_dir)
    
    def create_photos_tab(self):
        """ছবি ম্যানেজমেন্ট ট্যাব তৈরি করুন"""
        # Main container
        main_frame = tk.Frame(self.parent)
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Left panel - Member selection and upload
        left_panel = tk.Frame(main_frame, width=300, relief=tk.RAISED, borderwidth=2)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left_panel.pack_propagate(False)
        
        # Member selection
        tk.Label(left_panel, text="সদস্য নির্বাচন করুন:", 
                font=("Times New Roman", 12, "bold")).pack(pady=10, padx=10, anchor=tk.W)
        
        # Search member
        search_frame = tk.Frame(left_panel)
        search_frame.pack(fill=tk.X, padx=10, pady=5)
        
        tk.Label(search_frame, text="খুঁজুন:", font=("Times New Roman", 11)).pack(side=tk.LEFT)
        self.member_search = tk.Entry(search_frame, font=("Times New Roman", 11), width=20)
        self.member_search.pack(side=tk.LEFT, padx=5)
        
        tk.Button(search_frame, text="খুঁজুন", 
                 font=("Times New Roman", 10),
                 bg="#3498db",
                 fg="white",
                 command=self.search_member_photos).pack(side=tk.LEFT)
        
        # Member listbox
        tk.Label(left_panel, text="সদস্য তালিকা:", 
                font=("Times New Roman", 11, "bold")).pack(pady=10, padx=10, anchor=tk.W)
        
        list_frame = tk.Frame(left_panel)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.member_listbox = tk.Listbox(list_frame, 
                                         font=("Times New Roman", 11),
                                         yscrollcommand=scrollbar.set,
                                         height=15)
        self.member_listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.member_listbox.yview)
        
        self.member_listbox.bind('<<ListboxSelect>>', self.on_member_selected)
        
        # Load members
        self.load_members_for_photos()
        
        # Photo upload section
        tk.Label(left_panel, text="ছবি আপলোড:", 
                font=("Times New Roman", 12, "bold")).pack(pady=20, padx=10, anchor=tk.W)
        
        upload_frame = tk.Frame(left_panel)
        upload_frame.pack(fill=tk.X, padx=10, pady=5)
        
        self.upload_status = tk.Label(upload_frame, text="কোনো ছবি নির্বাচন করা হয়নি", 
                                     font=("Times New Roman", 10), fg="gray")
        self.upload_status.pack(pady=5)
        
        tk.Button(upload_frame, text="ছবি নির্বাচন করুন", 
                 font=("Times New Roman", 11),
                 bg="#27ae60",
                 fg="white",
                 command=self.select_photo).pack(pady=5)
        
        self.upload_btn = tk.Button(upload_frame, text="ছবি আপলোড করুন", 
                                   font=("Times New Roman", 11, "bold"),
                                   bg="#e67e22",
                                   fg="white",
                                   state=tk.DISABLED,
                                   command=self.upload_photo)
        self.upload_btn.pack(pady=5)
        
        # Right panel - Photo display
        right_panel = tk.Frame(main_frame, relief=tk.RAISED, borderwidth=2)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        tk.Label(right_panel, text="সদস্যের ছবি", 
                font=("Times New Roman", 14, "bold")).pack(pady=20)
        
        # Photo display frame
        self.photo_frame = tk.Frame(right_panel, bg='white', width=400, height=400)
        self.photo_frame.pack(pady=20)
        self.photo_frame.pack_propagate(False)
        
        # Default photo label
        self.photo_label = tk.Label(self.photo_frame, 
                                   text="ছবি লোড হচ্ছে...",
                                   font=("Times New Roman", 12),
                                   bg='white')
        self.photo_label.pack(expand=True)
        
        # Member info
        self.member_info_label = tk.Label(right_panel, 
                                         text="কোনো সদস্য নির্বাচন করা হয়নি",
                                         font=("Times New Roman", 12),
                                         justify=tk.LEFT)
        self.member_info_label.pack(pady=10, padx=20)
        
        # Action buttons
        action_frame = tk.Frame(right_panel)
        action_frame.pack(pady=20)
        
        self.delete_btn = tk.Button(action_frame, text="ছবি মুছে ফেলুন", 
                                   font=("Times New Roman", 11),
                                   bg="#e74c3c",
                                   fg="white",
                                   state=tk.DISABLED,
                                   command=self.delete_photo)
        self.delete_btn.pack(side=tk.LEFT, padx=5)
        
        self.view_full_btn = tk.Button(action_frame, text="বড় দেখুন", 
                                      font=("Times New Roman", 11),
                                      bg="#3498db",
                                      fg="white",
                                      state=tk.DISABLED,
                                      command=self.view_full_photo)
        self.view_full_btn.pack(side=tk.LEFT, padx=5)
        
        # Selected photo path
        self.selected_photo_path = None
        self.selected_member_id = None
        
    def load_members_for_photos(self):
        """ছবির জন্য সদস্য লোড করুন"""
        self.member_listbox.delete(0, tk.END)
        members = self.db.get_all_members()
        
        for member in members:
            member_id, name, rank, core, army_id = member[:5]
            display_text = f"{name} - {army_id} ({rank})"
            self.member_listbox.insert(tk.END, display_text)
            self.member_listbox.itemconfig(tk.END, {'bg': '#f0f0f0'})
    
    def search_member_photos(self):
        """ছবির জন্য সদস্য খুঁজুন"""
        query = self.member_search.get().strip()
        self.member_listbox.delete(0, tk.END)
        
        if query:
            members = self.db.search_members(query)
        else:
            members = self.db.get_all_members()
        
        for member in members:
            member_id, name, rank, core, army_id = member[:5]
            display_text = f"{name} - {army_id} ({rank})"
            self.member_listbox.insert(tk.END, display_text)
            self.member_listbox.itemconfig(tk.END, {'bg': '#f0f0f0'})
    
    def on_member_selected(self, event):
        """সদস্য নির্বাচন করলে"""
        selection = self.member_listbox.curselection()
        if not selection:
            return
        
        index = selection[0]
        display_text = self.member_listbox.get(index)
        
        # Extract member ID from display text
        try:
            # Get member ID from database
            members = self.db.get_all_members()
            if index < len(members):
                self.selected_member_id = members[index][0]
                self.load_member_photo()
                self.update_member_info(members[index])
        except Exception as e:
            messagebox.showerror("ত্রুটি", f"সদস্য লোড করতে সমস্যা: {str(e)}")
    
    def load_member_photo(self):
        """সদস্যের ছবি লোড করুন"""
        if not self.selected_member_id:
            return
        
        # Look for photo in photos directory
        photo_path = os.path.join(self.photos_dir, f"{self.selected_member_id}.jpg")
        
        if os.path.exists(photo_path):
            # Photo exists, display it
            self.display_photo(photo_path)
            self.delete_btn.config(state=tk.NORMAL)
            self.view_full_btn.config(state=tk.NORMAL)
        else:
            # No photo found
            self.photo_label.config(text="কোনো ছবি পাওয়া যায়নি", 
                                   image='', bg='white')
            self.delete_btn.config(state=tk.DISABLED)
            self.view_full_btn.config(state=tk.DISABLED)
    
    def display_photo(self, photo_path):
        """ছবি প্রদর্শন করুন"""
        try:
            # Load and resize image
            img = Image.open(photo_path)
            img.thumbnail((350, 350), Image.Resampling.LANCZOS)
            
            # Convert to PhotoImage
            photo = ImageTk.PhotoImage(img)
            
            # Update label
            self.photo_label.config(image=photo, text="", bg='white')
            self.photo_label.image = photo  # Keep a reference
            
        except Exception as e:
            self.photo_label.config(text=f"ছবি লোড করতে সমস্যা: {str(e)}", 
                                   image='', bg='white')
    
    def update_member_info(self, member_data):
        """সদস্য তথ্য আপডেট করুন"""
        member_id, name, rank, core, army_id, batch, regiment, mobile, email = member_data
        
        info_text = f"""
নাম: {name}
পদবী: {rank}
কোর: {core}
সেনা নম্বর: {army_id}
মোবাইল: {mobile}
        """
        
        if batch:
            info_text += f"ব্যাচ: {batch}\n"
        if regiment:
            info_text += f"রেজিমেন্ট: {regiment}\n"
        if email:
            info_text += f"ইমেইল: {email}"
        
        self.member_info_label.config(text=info_text)
    
    def select_photo(self):
        """ছবি নির্বাচন করুন"""
        filetypes = [
            ("Image files", "*.jpg *.jpeg *.png *.bmp *.gif"),
            ("JPEG files", "*.jpg *.jpeg"),
            ("PNG files", "*.png"),
            ("All files", "*.*")
        ]
        
        file_path = filedialog.askopenfilename(
            title="ছবি নির্বাচন করুন",
            filetypes=filetypes
        )
        
        if file_path:
            self.selected_photo_path = file_path
            self.upload_status.config(text=f"নির্বাচিত: {os.path.basename(file_path)}", fg="green")
            self.upload_btn.config(state=tk.NORMAL)
        else:
            self.selected_photo_path = None
            self.upload_status.config(text="কোনো ছবি নির্বাচন করা হয়নি", fg="gray")
            self.upload_btn.config(state=tk.DISABLED)
    
    def upload_photo(self):
        """ছবি আপলোড করুন"""
        if not self.selected_member_id:
            messagebox.showwarning("সতর্কতা", "দয়া করে প্রথমে একটি সদস্য নির্বাচন করুন")
            return
        
        if not self.selected_photo_path:
            messagebox.showwarning("সতর্কতা", "দয়া করে একটি ছবি নির্বাচন করুন")
            return
        
        try:
            # Create destination path
            dest_path = os.path.join(self.photos_dir, f"{self.selected_member_id}.jpg")
            
            # Convert image to JPEG if needed
            img = Image.open(self.selected_photo_path)
            
            # Convert to RGB if image has alpha channel
            if img.mode in ('RGBA', 'LA', 'P'):
                img = img.convert('RGB')
            
            # Save as JPEG
            img.save(dest_path, "JPEG", quality=85)
            
            messagebox.showinfo("সফল", "ছবি সফলভাবে আপলোড করা হয়েছে!")
            
            # Refresh photo display
            self.load_member_photo()
            
            # Reset upload status
            self.selected_photo_path = None
            self.upload_status.config(text="কোনো ছবি নির্বাচন করা হয়নি", fg="gray")
            self.upload_btn.config(state=tk.DISABLED)
            
        except Exception as e:
            messagebox.showerror("ত্রুটি", f"ছবি আপলোড করতে সমস্যা: {str(e)}")
    
    def delete_photo(self):
        """ছবি মুছে ফেলুন"""
        if not self.selected_member_id:
            return
        
        confirm = messagebox.askyesno("নিশ্চিত করুন", 
                                     "আপনি কি এই ছবিটি মুছে ফেলতে চান?\n\nএই কাজটি পূর্বাবস্থায় ফেরানো যাবে না।")
        
        if confirm:
            photo_path = os.path.join(self.photos_dir, f"{self.selected_member_id}.jpg")
            
            try:
                if os.path.exists(photo_path):
                    os.remove(photo_path)
                    messagebox.showinfo("সফল", "ছবি মুছে ফেলা হয়েছে!")
                    
                    # Refresh display
                    self.photo_label.config(text="কোনো ছবি পাওয়া যায়নি", 
                                           image='', bg='white')
                    self.delete_btn.config(state=tk.DISABLED)
                    self.view_full_btn.config(state=tk.DISABLED)
                else:
                    messagebox.showwarning("সতর্কতা", "ছবিটি ইতিমধ্যে মুছে ফেলা হয়েছে")
                    
            except Exception as e:
                messagebox.showerror("ত্রুটি", f"ছবি মুছতে সমস্যা: {str(e)}")
    
    def view_full_photo(self):
        """ছবি বড় করে দেখুন"""
        if not self.selected_member_id:
            return
        
        photo_path = os.path.join(self.photos_dir, f"{self.selected_member_id}.jpg")
        
        if not os.path.exists(photo_path):
            messagebox.showwarning("সতর্কতা", "কোনো ছবি পাওয়া যায়নি")
            return
        
        # Create new window for full photo
        photo_window = tk.Toplevel(self.parent)
        photo_window.title("ছবি - সম্পূর্ণ দেখুন")
        photo_window.geometry("600x600")
        
        try:
            # Load full image
            img = Image.open(photo_path)
            photo = ImageTk.PhotoImage(img)
            
            # Create label with image
            photo_label = tk.Label(photo_window, image=photo)
            photo_label.image = photo  # Keep reference
            photo_label.pack(expand=True, fill=tk.BOTH)
            
            # Add close button
            tk.Button(photo_window, text="বন্ধ করুন", 
                     font=("Times New Roman", 11),
                     bg="#e74c3c",
                     fg="white",
                     command=photo_window.destroy).pack(pady=10)
            
        except Exception as e:
            tk.Label(photo_window, text=f"ছবি লোড করতে সমস্যা: {str(e)}",
                    font=("Times New Roman", 12)).pack(pady=50)