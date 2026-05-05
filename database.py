# database.py - ডাটাবেস ম্যানেজমেন্ট
import sqlite3
from datetime import datetime

class DatabaseManager:
    def __init__(self, db_name='veteran_data.db'):
        self.db_name = db_name
        self.conn = None
        self.cursor = None
        self.connect()
        self.create_tables()
    
    def connect(self):
        """ডাটাবেস কানেক্ট করুন"""
        self.conn = sqlite3.connect(self.db_name)
        self.cursor = self.conn.cursor()
    
    def create_tables(self):
        """সকল টেবিল তৈরি করুন"""
        # সদস্য টেবিল (core কলাম যোগ করুন)
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS members (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                rank TEXT NOT NULL,
                core TEXT NOT NULL,  -- নতুন কলাম
                army_id TEXT UNIQUE,
                batch TEXT,
                regiment TEXT,
                retirement_date TEXT,
                mobile TEXT NOT NULL,
                email TEXT,
                address TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # গ্রুপ টেবিল
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS groups (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                description TEXT,
                category TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # ইভেন্ট টেবিল
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS events (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                event_date TEXT,
                location TEXT,
                description TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        self.conn.commit()
    
    def add_member(self, member_data):
        """নতুন সদস্য যোগ করুন"""
        try:
            self.cursor.execute('''
                INSERT INTO members (name, rank, core, army_id, batch, regiment, 
                                   retirement_date, mobile, email, address)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', member_data)
            self.conn.commit()
            return True, "সদস্য সংরক্ষিত হয়েছে!"
        except sqlite3.IntegrityError:
            return False, "এই সেনা নম্বর ইতিমধ্যে রেজিস্টার্ড!"
        except Exception as e:
            return False, f"সংরক্ষণ করতে সমস্যা: {str(e)}"
    
    def get_all_members(self):
        """সকল সদস্য পান"""
        self.cursor.execute("SELECT id, name, rank, core, army_id, batch, regiment, mobile, email FROM members ORDER BY name")
        return self.cursor.fetchall()
    
    def search_members(self, query):
        """সদস্য খুঁজুন"""
        self.cursor.execute('''
            SELECT id, name, rank, core, army_id, batch, regiment, mobile, email 
            FROM members 
            WHERE name LIKE ? OR rank LIKE ? OR core LIKE ? OR army_id LIKE ? OR mobile LIKE ? OR email LIKE ?
            ORDER BY name
        ''', (f"%{query}%", f"%{query}%", f"%{query}%", f"%{query}%", f"%{query}%", f"%{query}%"))
        return self.cursor.fetchall()
    
    def get_member_details(self, member_id):
        """একটি সদস্যের বিস্তারিত তথ্য পান"""
        self.cursor.execute("SELECT * FROM members WHERE id = ?", (member_id,))
        return self.cursor.fetchone()
    
    def update_member(self, member_id, member_data):
        """সদস্য তথ্য আপডেট করুন"""
        try:
            self.cursor.execute('''
                UPDATE members 
                SET name=?, rank=?, core=?, army_id=?, batch=?, regiment=?, 
                    retirement_date=?, mobile=?, email=?, address=?
                WHERE id=?
            ''', member_data + (member_id,))
            self.conn.commit()
            return True, "তথ্য আপডেট করা হয়েছে!"
        except Exception as e:
            return False, f"আপডেট করতে সমস্যা: {str(e)}"
    
    def delete_member(self, member_id):
        """সদস্য মুছে ফেলুন"""
        try:
            self.cursor.execute("DELETE FROM members WHERE id = ?", (member_id,))
            self.conn.commit()
            return True, "সদস্য মুছে ফেলা হয়েছে!"
        except Exception as e:
            return False, f"মুছে ফেলতে সমস্যা: {str(e)}"
    
    def add_event(self, event_data):
        """নতুন ইভেন্ট যোগ করুন"""
        try:
            self.cursor.execute('''
                INSERT INTO events (title, event_date, location, description)
                VALUES (?, ?, ?, ?)
            ''', event_data)
            self.conn.commit()
            return True, "ইভেন্ট সংরক্ষিত হয়েছে!"
        except Exception as e:
            return False, f"ইভেন্ট সংরক্ষণ করতে সমস্যা: {str(e)}"
    
    def get_all_events(self):
        """সকল ইভেন্ট পান"""
        self.cursor.execute("SELECT id, title, event_date, location FROM events ORDER BY event_date")
        return self.cursor.fetchall()
    
    def get_event_details(self, event_id):
        """একটি ইভেন্টের বিস্তারিত তথ্য পান"""
        self.cursor.execute("SELECT * FROM events WHERE id = ?", (event_id,))
        return self.cursor.fetchone()
    
    def update_event(self, event_id, event_data):
        """ইভেন্ট তথ্য আপডেট করুন"""
        try:
            self.cursor.execute('''
                UPDATE events 
                SET title=?, event_date=?, location=?, description=?
                WHERE id=?
            ''', event_data + (event_id,))
            self.conn.commit()
            return True, "ইভেন্ট আপডেট করা হয়েছে!"
        except Exception as e:
            return False, f"ইভেন্ট আপডেট করতে সমস্যা: {str(e)}"
    
    def delete_event(self, event_id):
        """ইভেন্ট মুছে ফেলুন"""
        try:
            self.cursor.execute("DELETE FROM events WHERE id = ?", (event_id,))
            self.conn.commit()
            return True, "ইভেন্ট মুছে ফেলা হয়েছে!"
        except Exception as e:
            return False, f"ইভেন্ট মুছে ফেলতে সমস্যা: {str(e)}"
    
    def get_member_count(self):
        """মোট সদস্য সংখ্যা পান"""
        self.cursor.execute("SELECT COUNT(*) FROM members")
        return self.cursor.fetchone()[0]
    
    def get_event_count(self):
        """মোট ইভেন্ট সংখ্যা পান"""
        self.cursor.execute("SELECT COUNT(*) FROM events")
        return self.cursor.fetchone()[0]
    
    def close(self):
        """ডাটাবেস কানেকশন বন্ধ করুন"""
        if self.conn:
            self.conn.close()