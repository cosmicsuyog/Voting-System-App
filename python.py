import os
import math
import random
import smtplib
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
import os
from datetime import datetime
import random
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import threading
import re
from PIL import Image, ImageTk

class StudentVotingSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Election Voting System")
        self.root.geometry("1300x800")
        self.root.configure(bg='#f0f8ff')
        
        # Admin and Master Key configuration
        self.admin_password = "admin123"  # Default password
        self.master_key = ""  # Will be generated and sent via email
        self.master_key_used = False
        self.otp = ""
        self.otp_creation_time = None
        
        # ✅ FIXED EMAIL CONFIGURATION
        self.organization_email = "organization@gmail.com"  # Fixed organization email
        
        # Email configuration
        self.smtp_server = "smtp.gmail.com"
        self.smtp_port = 587
        self.sender_email = "example@gmail.com"  # Your email
        self.sender_password = "enter your app password"  # Your app password
        
        # Initialize data with categories and candidates
        self.categories = {
            "Sports": [
                {"id": 1, "name": "Nabajit", "votes": 0, "image": "default.jpg", "details": "Cricket Captain"},
                {"id": 2, "name": "vitali", "votes": 0, "image": "default.jpg", "details": "Basketball Player"},
                {"id": 3, "name": "rakesh", "votes": 0, "image": "default.jpg", "details": "Football Player"},
                {"id": 4, "name": "anup", "votes": 0, "image": "default.jpg", "details": "Athletics"},
                {"id": 5, "name": "djnsn", "votes": 0, "image": "default.jpg", "details": "Swimming"}
            ],
            "Academic": [
                {"id": 6, "name": "Anjali Mishra", "votes": 0, "image": "default.jpg", "details": "Science Topper"},
                {"id": 7, "name": "Rahul Verma", "votes": 0, "image": "default.jpg", "details": "Maths Expert"},
                {"id": 8, "name": "Neha Gupta", "votes": 0, "image": "default.jpg", "details": "Research Scholar"},
                {"id": 9, "name": "Karan Malhotra", "votes": 0, "image": "default.jpg", "details": "Academic Leader"},
                {"id": 10, "name": "Pooja Joshi", "votes": 0, "image": "default.jpg", "details": "Study Coordinator"}
            ],
            "Cultural": [
                {"id": 11, "name": "Divya Nair", "votes": 0, "image": "default.jpg", "details": "Classical Dancer"},
                {"id": 12, "name": "Rohit Mehta", "votes": 0, "image": "default.jpg", "details": "Singer"},
                {"id": 13, "name": "Ananya Das", "votes": 0, "image": "default.jpg", "details": "Drama Artist"},
                {"id": 14, "name": "Siddharth Roy", "votes": 0, "image": "default.jpg", "details": "Painter"},
                {"id": 15, "name": "Meera Krishnan", "votes": 0, "image": "default.jpg", "details": "Musician"}
            ],
            "Leadership": [
                {"id": 16, "name": "Arjun Kapoor", "votes": 0, "image": "default.jpg", "details": "Student President"},
                {"id": 17, "name": "Nisha Reddy", "votes": 0, "image": "default.jpg", "details": "Vice President"},
                {"id": 18, "name": "Varun Singh", "votes": 0, "image": "default.jpg", "details": "Secretary"},
                {"id": 19, "name": "Ishaani Roy", "votes": 0, "image": "default.jpg", "details": "Treasurer"},
                {"id": 20, "name": "Kunal Basu", "votes": 0, "image": "default.jpg", "details": "Coordinator"}
            ],
            "English Leader": [
                {"id": 21, "name": "Tanya Sen", "votes": 0, "image": "default.jpg", "details": "Debate Champion"},
                {"id": 22, "name": "Rohan Banerjee", "votes": 0, "image": "default.jpg", "details": "Public Speaker"},
                {"id": 23, "name": "Anjali Chatterjee", "votes": 0, "image": "default.jpg", "details": "Writer"},
                {"id": 24, "name": "Soham Das", "votes": 0, "image": "default.jpg", "details": "Poet"},
                {"id": 25, "name": "Priyanka Roy", "votes": 0, "image": "default.jpg", "details": "Orator"}
            ],
            "Assamese Leader": [
                {"id": 26, "name": "Bhabesh Kalita", "votes": 0, "image": "default.jpg", "details": "Cultural Ambassador"},
                {"id": 27, "name": "Monalisa Saikia", "votes": 0, "image": "default.jpg", "details": "Language Expert"},
                {"id": 28, "name": "Hiren Bora", "votes": 0, "image": "default.jpg", "details": "Traditional Artist"},
                {"id": 29, "name": "Jahnvi Sharma", "votes": 0, "image": "default.jpg", "details": "Folk Singer"},
                {"id": 30, "name": "Dipankar Das", "votes": 0, "image": "default.jpg", "details": "Cultural Leader"}
            ],
            "Social Service Leader": [
                {"id": 31, "name": "Rima Choudhury", "votes": 0, "image": "default.jpg", "details": "NGO Volunteer"},
                {"id": 32, "name": "Abhishek Roy", "votes": 0, "image": "default.jpg", "details": "Community Worker"},
                {"id": 33, "name": "Sunita Patel", "votes": 0, "image": "default.jpg", "details": "Social Activist"},
                {"id": 34, "name": "Manish Kumar", "votes": 0, "image": "default.jpg", "details": "Charity Organizer"},
                {"id": 35, "name": "Lipika Das", "votes": 0, "image": "default.jpg", "details": "Volunteer Leader"}
            ],
            "Arts": [
                {"id": 36, "name": "Ritwik Sen", "votes": 0, "image": "default.jpg", "details": "Fine Artist"},
                {"id": 37, "name": "Tanvi Malhotra", "votes": 0, "image": "default.jpg", "details": "Sculptor"},
                {"id": 38, "name": "Arpita Bose", "votes": 0, "image": "default.jpg", "details": "Photographer"},
                {"id": 39, "name": "Sayan Dutta", "votes": 0, "image": "default.jpg", "details": "Graphic Designer"},
                {"id": 40, "name": "Nandini Roy", "votes": 0, "image": "default.jpg", "details": "Painter"}
            ],
            "Science": [
                {"id": 41, "name": "Dr. Ankit Verma", "votes": 0, "image": "default.jpg", "details": "Research Scientist"},
                {"id": 42, "name": "Dr. Sneha Joshi", "votes": 0, "image": "default.jpg", "details": "Lab Coordinator"},
                {"id": 43, "name": "Rahul Mehta", "votes": 0, "image": "default.jpg", "details": "Science Innovator"},
                {"id": 44, "name": "Priya Nair", "votes": 0, "image": "default.jpg", "details": "Experiment Expert"},
                {"id": 45, "name": "Vikram Das", "votes": 0, "image": "default.jpg", "details": "Tech Researcher"}
            ],
            "Debate": [
                {"id": 46, "name": "Anirban Ghosh", "votes": 0, "image": "default.jpg", "details": "Debate Champion"},
                {"id": 47, "name": "Sreemoyee Das", "votes": 0, "image": "default.jpg", "details": "Public Speaker"},
                {"id": 48, "name": "Rajdeep Roy", "votes": 0, "image": "default.jpg", "details": "Orator"},
                {"id": 49, "name": "Ishita Sen", "votes": 0, "image": "default.jpg", "details": "Argument Expert"},
                {"id": 50, "name": "Abhinav Kumar", "votes": 0, "image": "default.jpg", "details": "Discussion Leader"}
            ],
            "Environment": [
                {"id": 51, "name": "Green Earth Club", "votes": 0, "image": "default.jpg", "details": "Eco Warrior"},
                {"id": 52, "name": "Nature Lovers", "votes": 0, "image": "default.jpg", "details": "Environmentalist"},
                {"id": 53, "name": "Eco Savers", "votes": 0, "image": "default.jpg", "details": "Climate Activist"},
                {"id": 54, "name": "Green Team", "votes": 0, "image": "default.jpg", "details": "Sustainability Expert"},
                {"id": 55, "name": "Earth Protectors", "votes": 0, "image": "default.jpg", "details": "Conservationist"}
            ],
            "Media": [
                {"id": 56, "name": "News Team", "votes": 0, "image": "default.jpg", "details": "Media Coordinator"},
                {"id": 57, "name": "Press Club", "votes": 0, "image": "default.jpg", "details": "Journalist"},
                {"id": 58, "name": "Media House", "votes": 0, "image": "default.jpg", "details": "Reporter"},
                {"id": 59, "name": "Broadcast Team", "votes": 0, "image": "default.jpg", "details": "Anchor"},
                {"id": 60, "name": "Digital Media", "votes": 0, "image": "default.jpg", "details": "Content Creator"}
            ],
            "Technology": [
                {"id": 61, "name": "Tech Innovators", "votes": 0, "image": "default.jpg", "details": "Programmer"},
                {"id": 62, "name": "Code Masters", "votes": 0, "image": "default.jpg", "details": "Developer"},
                {"id": 63, "name": "Digital Wizards", "votes": 0, "image": "default.jpg", "details": "IT Expert"},
                {"id": 64, "name": "Tech Gurus", "votes": 0, "image": "default.jpg", "details": "Software Engineer"},
                {"id": 65, "name": "Innovation Team", "votes": 0, "image": "default.jpg", "details": "Tech Leader"}
            ],
            "Community": [
                {"id": 66, "name": "Community Builders", "votes": 0, "image": "default.jpg", "details": "Social Worker"},
                {"id": 67, "name": "Unity Group", "votes": 0, "image": "default.jpg", "details": "Community Leader"},
                {"id": 68, "name": "Harmony Team", "votes": 0, "image": "default.jpg", "details": "Volunteer"},
                {"id": 69, "name": "Together Group", "votes": 0, "image": "default.jpg", "details": "Organizer"},
                {"id": 70, "name": "Community First", "votes": 0, "image": "default.jpg", "details": "Coordinator"}
            ]
        }
        
        # Initialize runtime data
        self.voters = set()
        self.total_votes = 0
        self.current_voter_selections = {}
        self.current_category_index = 0
        self.all_candidates = []
        for category_candidates in self.categories.values():
            self.all_candidates.extend(category_candidates)

        # Load persisted data if any
        self.load_data()

        # Create images directory if not exists
        os.makedirs('candidate_photos', exist_ok=True)
        
        # Default photo
        self.default_photo = self.create_default_photo()

        # Create GUI
        self.create_welcome_screen()

    def create_default_photo(self):
        # Create a default blank photo
        image = Image.new('RGB', (150, 150), color='#3498db')
        return ImageTk.PhotoImage(image)

    def load_candidate_photo(self, candidate):
        photo_path = f"candidate_photos/{candidate['id']}.jpg"
        if os.path.exists(photo_path):
            try:
                image = Image.open(photo_path)
                image = image.resize((150, 150), Image.Resampling.LANCZOS)
                return ImageTk.PhotoImage(image)
            except:
                return self.default_photo
        return self.default_photo

    def create_welcome_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()
            
        # Main container
        main_container = tk.Frame(self.root, bg='#f8f9fa')
        main_container.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(main_container, text="🏆 Student Election Voting System", 
                              font=('Arial', 24, 'bold'), bg='#f8f9fa', fg='#2c3e50')
        title_label.pack(pady=20)
        
        # Instructions
        instructions_text = (
            "🎯 IMPORTANT VOTING RULES:\n\n"
            "• You must select EXACTLY ONE candidate from EACH category\n"
            "• Total 14 categories with 5 candidates each\n"
            "• Click 'SELECT' button below candidate photo to vote\n"
            "• After selecting a candidate, you will automatically move to next category\n"
            "• You cannot skip any category - selection is mandatory\n"
            "• Once submitted, votes cannot be changed\n"
        )
        
        instructions = tk.Label(main_container, text=instructions_text,
                               font=('Arial', 12), bg='#fff3cd', fg='#856404', 
                               justify='left', relief='solid', bd=1, padx=20, pady=15)
        instructions.pack(pady=15, fill='x')
        
        # Buttons
        button_frame = tk.Frame(main_container, bg='#f8f9fa')
        button_frame.pack(pady=25)
        
        vote_btn = tk.Button(button_frame, text="🚀 Start Voting", font=('Arial', 14, 'bold'), 
                            bg='#3498db', fg='white', width=20, height=2,
                            command=self.start_category_voting)
        vote_btn.grid(row=0, column=0, padx=15, pady=10)
        
        admin_btn = tk.Button(button_frame, text="👨‍💼 Admin Panel", font=('Arial', 14), 
                             bg='#2ecc71', fg='white', width=20, height=2,
                             command=self.create_admin_login_screen)  # Directly go to login screen
        admin_btn.grid(row=0, column=1, padx=15, pady=10)
        
        # Statistics
        stats_frame = tk.Frame(main_container, bg='#e9ecef', relief='solid', bd=1)
        stats_frame.pack(pady=15, fill='x')
        
        stats_text = f"📊 Total Votes: {self.total_votes} | 👥 Voters: {len(self.voters)} | 🎯 Categories: {len(self.categories)}"
        stats_label = tk.Label(stats_frame, text=stats_text, 
                              font=('Arial', 12), bg='#e9ecef', fg='#495057')
        stats_label.pack(pady=10)

    def create_admin_login_screen(self):
        """NEW: Direct admin login screen with both options"""
        for widget in self.root.winfo_children():
            widget.destroy()
            
        login_frame = tk.Frame(self.root, bg='#f8f9fa')
        login_frame.pack(expand=True, fill='both', padx=40, pady=40)
        
        # Title
        title_label = tk.Label(login_frame, text="🔐 Admin Authentication", 
                              font=('Arial', 24, 'bold'), bg='#f8f9fa', fg='#2c3e50')
        title_label.pack(pady=20)
        
        # Instructions
        instructions = tk.Label(login_frame, 
                               text="Choose your authentication method to access admin panel",
                               font=('Arial', 14), bg='#f8f9fa', fg='#6c757d')
        instructions.pack(pady=10)
        
        # Main container for both methods
        main_container = tk.Frame(login_frame, bg='#f8f9fa')
        main_container.pack(expand=True, fill='both', pady=30)
        
        # Left side - Regular Password Login
        left_frame = tk.Frame(main_container, bg='#f8f9fa', relief='raised', bd=2)
        left_frame.pack(side='left', expand=True, fill='both', padx=10)
        
        # Password Login Section
        password_header = tk.Label(left_frame, text="🔑 Regular Password Login", 
                                  font=('Arial', 16, 'bold'), bg='#3498db', fg='white',
                                  padx=20, pady=15)
        password_header.pack(fill='x')
        
        password_content = tk.Frame(left_frame, bg='#f8f9fa')
        password_content.pack(expand=True, fill='both', padx=20, pady=20)
        
        tk.Label(password_content, text="Admin Password:", 
                font=('Arial', 12), bg='#f8f9fa').pack(anchor='w', pady=10)
        
        self.password_entry = tk.Entry(password_content, font=('Arial', 14), 
                                      width=25, show="*")
        self.password_entry.pack(fill='x', pady=5)
        self.password_entry.focus()
        
        # Show password checkbox
        self.show_password_var = tk.BooleanVar()
        show_password_cb = tk.Checkbutton(password_content, text="Show Password", 
                                         variable=self.show_password_var,
                                         command=self.toggle_password_visibility,
                                         font=('Arial', 11), bg='#f8f9fa')
        show_password_cb.pack(anchor='w', pady=5)
        
        password_login_btn = tk.Button(password_content, text="Login with Password", 
                                      font=('Arial', 12, 'bold'), 
                                      bg='#3498db', fg='white',
                                      command=self.verify_admin_password,
                                      width=20, pady=8)
        password_login_btn.pack(pady=20)
        
        # Right side - Master Key Login
        right_frame = tk.Frame(main_container, bg='#f8f9fa', relief='raised', bd=2)
        right_frame.pack(side='right', expand=True, fill='both', padx=10)
        
        # Master Key Section
        master_key_header = tk.Label(right_frame, text="🔐 Master Key Access", 
                                    font=('Arial', 16, 'bold'), bg='#e74c3c', fg='white',
                                    padx=20, pady=15)
        master_key_header.pack(fill='x')
        
        master_key_content = tk.Frame(right_frame, bg='#f8f9fa')
        master_key_content.pack(expand=True, fill='both', padx=20, pady=20)
        
        # Organization Email Display
        org_frame = tk.Frame(master_key_content, bg='#e8f5e8', relief='solid', bd=1)
        org_frame.pack(fill='x', pady=10)
        
        org_label = tk.Label(org_frame, 
                            text=f"🏢 Organization Email: {self.organization_email}",
                            font=('Arial', 11, 'bold'), bg='#e8f5e8', fg='#2e7d32')
        org_label.pack(pady=8)
        
        # OTP Section
        otp_frame = tk.Frame(master_key_content, bg='#f8f9fa')
        otp_frame.pack(fill='x', pady=15)
        
        tk.Label(otp_frame, text="Enter OTP:", 
                font=('Arial', 12), bg='#f8f9fa').pack(anchor='w')
        
        self.otp_entry = tk.Entry(otp_frame, font=('Arial', 14), 
                                 width=20, justify='center')
        self.otp_entry.pack(fill='x', pady=5)
        
        # OTP Buttons
        otp_button_frame = tk.Frame(master_key_content, bg='#f8f9fa')
        otp_button_frame.pack(fill='x', pady=10)
        
        send_otp_btn = tk.Button(otp_button_frame, text="📧 Send OTP", 
                                font=('Arial', 11), bg='#28a745', fg='white',
                                command=self.send_otp_email,
                                width=12)
        send_otp_btn.pack(side='left', padx=5)
        
        verify_otp_btn = tk.Button(otp_button_frame, text="✅ Verify OTP", 
                                  font=('Arial', 11), bg='#17a2b8', fg='white',
                                  command=self.verify_otp_and_send_master_key,
                                  width=12)
        verify_otp_btn.pack(side='left', padx=5)
        
        # Master Key Display
        master_key_frame = tk.Frame(master_key_content, bg='#f8f9fa')
        master_key_frame.pack(fill='x', pady=15)
        
        tk.Label(master_key_frame, text="Master Key:", 
                font=('Arial', 12), bg='#f8f9fa').pack(anchor='w')
        
        self.master_key_entry = tk.Entry(master_key_frame, font=('Arial', 14), 
                                        width=25, justify='center')
        self.master_key_entry.pack(fill='x', pady=5)
        
        master_key_login_btn = tk.Button(master_key_content, text="Login with Master Key", 
                                        font=('Arial', 12, 'bold'), 
                                        bg='#e74c3c', fg='white',
                                        command=self.verify_master_key_login,
                                        width=20, pady=8)
        master_key_login_btn.pack(pady=10)
        
        # Status label for OTP/Master Key
        self.status_label = tk.Label(master_key_content, text="", 
                                    font=('Arial', 10), bg='#f8f9fa', fg='#dc3545')
        self.status_label.pack(pady=5)
        
        # Information section
        info_frame = tk.Frame(master_key_content, bg='#fff3cd', relief='solid', bd=1)
        info_frame.pack(fill='x', pady=10)
        
        info_text = "💡 Master Key Process:\n1. Click 'Send OTP'\n2. Check organization email\n3. Enter OTP & click 'Verify OTP'\n4. Master key will appear automatically\n5. Click 'Login with Master Key'"
        info_label = tk.Label(info_frame, text=info_text, 
                             font=('Arial', 9), bg='#fff3cd', fg='#856404',
                             justify='left')
        info_label.pack(pady=8)
        
        # Back button
        back_btn = tk.Button(login_frame, text="← Back to Main Menu", 
                            font=('Arial', 12), bg='#6c757d', fg='white', 
                            command=self.create_welcome_screen)
        back_btn.pack(pady=20)
        
        # Bind Enter key to password login
        self.password_entry.bind('<Return>', lambda event: self.verify_admin_password())
        self.master_key_entry.bind('<Return>', lambda event: self.verify_master_key_login())

    def toggle_password_visibility(self):
        if self.show_password_var.get():
            self.password_entry.config(show="")
        else:
            self.password_entry.config(show="*")

    def send_otp_email(self):
        """Send OTP to organization email"""
        try:
            # Generate OTP
            self.otp = str(random.randint(100000, 999999))
            self.otp_creation_time = datetime.now()
            
            self.status_label.config(text="📧 Sending OTP to organization email...", fg='#17a2b8')
            
            # Send email in a separate thread to avoid GUI freezing
            threading.Thread(target=self._send_otp_email_thread, daemon=True).start()
            
        except Exception as e:
            self.status_label.config(text=f"❌ Error: {str(e)}", fg='#dc3545')

    def _send_otp_email_thread(self):
        """Thread function to send OTP email"""
        try:
            # Create message
            subject = "🔐 OTP for Master Key Access - Student Voting System"
            body = f"""
Dear Administrator,

Your One-Time Password (OTP) for master key access is:

🔢 OTP CODE: {self.otp}

This OTP is valid for 10 minutes.

Please enter this OTP in the application to receive your master key.

📍 Organization: Student Voting System
📧 Email: {self.organization_email}
⏰ Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

Best regards,
Student Election Voting System
            """
            
            # Send email
            success = self._send_email(self.organization_email, subject, body)
            
            if success:
                # Update GUI in main thread
                self.root.after(0, lambda: self.status_label.config(
                    text=f"✅ OTP sent successfully to {self.organization_email}", 
                    fg='#28a745'
                ))
            else:
                self.root.after(0, lambda: self.status_label.config(
                    text="❌ Failed to send OTP. Please check email configuration.", 
                    fg='#dc3545'
                ))
            
        except Exception as e:
            # Update GUI in main thread
            self.root.after(0, lambda: self.status_label.config(
                text=f"❌ Failed to send OTP: {str(e)}", 
                fg='#dc3545'
            ))

    def verify_otp_and_send_master_key(self):
        """Verify OTP and generate master key"""
        entered_otp = self.otp_entry.get().strip()
        
        if not entered_otp:
            messagebox.showerror("Error", "Please enter the OTP")
            return
            
        # Check if OTP exists and is not expired
        if not self.otp:
            messagebox.showerror("Error", "No OTP generated. Please request an OTP first.")
            return
            
        # Check OTP expiration (10 minutes)
        if self.otp_creation_time:
            time_diff = (datetime.now() - self.otp_creation_time).total_seconds()
            if time_diff > 600:  # 10 minutes
                messagebox.showerror("Error", "OTP has expired. Please request a new OTP.")
                self.otp = ""
                self.status_label.config(text="OTP expired. Please request new OTP.", fg='#dc3545')
                return
        
        if entered_otp != self.otp:
            messagebox.showerror("Error", "Invalid OTP. Please try again.")
            self.otp_entry.delete(0, tk.END)
            self.otp_entry.focus()
            return
        
        # Generate and display master key
        self.master_key = self._generate_master_key()
        self.master_key_used = False
        
        # Auto-fill the master key field
        self.master_key_entry.delete(0, tk.END)
        self.master_key_entry.insert(0, self.master_key)
        
        self.status_label.config(text="✅ Master key generated successfully! Click 'Login with Master Key'", fg='#28a745')
        
        # Clear OTP field
        self.otp_entry.delete(0, tk.END)
        self.otp = ""  # Invalidate OTP after use

    def verify_master_key_login(self):
        """Verify master key for login"""
        entered_master_key = self.master_key_entry.get().strip()
        
        if not entered_master_key:
            messagebox.showerror("Error", "Please enter the master key")
            return
        
        # Check master key
        if self.master_key and entered_master_key == self.master_key:
            if not self.master_key_used:
                self.master_key_used = True
                self.save_data()  # Save the used state
                messagebox.showinfo("Master Key Accepted", 
                                  "✅ Master key accepted! This key is now invalidated.")
                self.create_admin_screen()
            else:
                messagebox.showerror("Master Key Used", 
                                   "❌ This master key has already been used!")
                self.master_key_entry.delete(0, tk.END)
                self.master_key_entry.focus()
        else:
            messagebox.showerror("Access Denied", 
                               "❌ Invalid master key! Please generate a new one using OTP.")
            self.master_key_entry.delete(0, tk.END)
            self.master_key_entry.focus()

    def verify_admin_password(self):
        """Verify regular admin password"""
        entered_password = self.password_entry.get().strip()
        
        if not entered_password:
            messagebox.showerror("Error", "Please enter the admin password")
            return
        
        # Check regular password
        if entered_password == self.admin_password:
            self.create_admin_screen()
        else:
            messagebox.showerror("Access Denied", 
                               "❌ Incorrect password! Please try again.")
            self.password_entry.delete(0, tk.END)
            self.password_entry.focus()

    def _generate_master_key(self):
        """Generate a secure random master key"""
        import secrets
        import string
        
        # Generate 16-character alphanumeric key with special characters
        alphabet = string.ascii_letters + string.digits + "!@#$%^&*"
        master_key = ''.join(secrets.choice(alphabet) for _ in range(16))
        
        # Save immediately
        self.master_key = master_key
        self.master_key_used = False
        self.save_data()
        
        return master_key

    def _send_email(self, recipient, subject, body):
        """Send email using SMTP with better error handling"""
        try:
            # Create message
            msg = MIMEMultipart()
            msg['From'] = self.sender_email
            msg['To'] = recipient
            msg['Subject'] = subject
            
            # Add body to email
            msg.attach(MIMEText(body, 'plain'))
            
            # Create server with timeout
            server = smtplib.SMTP(self.smtp_server, self.smtp_port, timeout=30)
            server.starttls()  # Enable security
            
            # Login to server
            server.login(self.sender_email, self.sender_password)
            
            # Send email
            text = msg.as_string()
            server.sendmail(self.sender_email, recipient, text)
            
            # Close connection
            server.quit()
            
            print(f"✅ Email sent successfully to {recipient}")
            return True
            
        except smtplib.SMTPAuthenticationError:
            print("❌ Email authentication failed. Check your email and app password.")
            messagebox.showerror("Email Error", 
                               "❌ Email authentication failed!\n\n"
                               "Please check:\n"
                               "1. Your email address and app password\n"
                               "2. That you've enabled 2-factor authentication\n"
                               "3. That you're using an App Password, not your regular password")
            return False
        except smtplib.SMTPException as e:
            print(f"❌ SMTP error occurred: {str(e)}")
            messagebox.showerror("Email Error", f"SMTP error: {str(e)}")
            return False
        except Exception as e:
            print(f"❌ Failed to send email: {str(e)}")
            messagebox.showerror("Email Error", f"Failed to send email: {str(e)}")
            return False

    def create_admin_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()
            
        admin_frame = tk.Frame(self.root, bg='#f8f9fa')
        admin_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        title_label = tk.Label(admin_frame, text="👨‍💼 Admin Panel - Election Management", 
                              font=('Arial', 20, 'bold'), bg='#f8f9fa', fg='#2c3e50')
        title_label.pack(pady=15)

        # Statistics
        stats_frame = tk.Frame(admin_frame, bg='#343a40', relief='raised', bd=2)
        stats_frame.pack(pady=15, fill='x')

        stats_label = tk.Label(stats_frame, text="📊 ELECTION STATISTICS", 
                              font=('Arial', 14, 'bold'), bg='#343a40', fg='white')
        stats_label.pack(pady=10)

        stats_text = f"Total Votes: {self.total_votes} | Unique Voters: {len(self.voters)} | Categories: {len(self.categories)}"
        stats_details = tk.Label(stats_frame, text=stats_text, 
                                font=('Arial', 12), bg='#343a40', fg='#adb5bd')
        stats_details.pack(pady=8)

        # Admin buttons
        button_frame = tk.Frame(admin_frame, bg='#f8f9fa')
        button_frame.pack(pady=20)
        
        view_results_btn = tk.Button(button_frame, text="📈 View Results", font=('Arial', 12), 
                                    bg='#3498db', fg='white', width=15,
                                    command=self.show_detailed_results)
        view_results_btn.grid(row=0, column=0, padx=5, pady=5)
        
        export_btn = tk.Button(button_frame, text="💾 Export Results", font=('Arial', 12), 
                              bg='#2ecc71', fg='white', width=15,
                              command=self.export_results)
        export_btn.grid(row=0, column=1, padx=5, pady=5)
        
        upload_photos_btn = tk.Button(button_frame, text="📷 Upload Photos", font=('Arial', 12), 
                                     bg='#9b59b6', fg='white', width=15,
                                     command=self.upload_candidate_photos)
        upload_photos_btn.grid(row=0, column=2, padx=5, pady=5)
        
        reset_btn = tk.Button(button_frame, text="🔄 Reset Election", font=('Arial', 12), 
                             bg='#e74c3c', fg='white', width=15,
                             command=self.reset_election)
        reset_btn.grid(row=1, column=0, padx=5, pady=5)
        
        manage_candidates_btn = tk.Button(button_frame, text="👥 Manage Candidates", font=('Arial', 12), 
                                         bg='#f39c12', fg='white', width=15,
                                         command=self.manage_candidates)
        manage_candidates_btn.grid(row=1, column=1, padx=5, pady=5)

        change_password_btn = tk.Button(button_frame, text="🔑 Change Password", font=('Arial', 12), 
                                      bg='#8e44ad', fg='white', width=15,
                                      command=self.change_admin_password)
        change_password_btn.grid(row=1, column=2, padx=5, pady=5)
        
        back_btn = tk.Button(button_frame, text="← Back to Main", font=('Arial', 12), 
                            bg='#6c757d', fg='white', width=15,
                            command=self.create_welcome_screen)
        back_btn.grid(row=2, column=1, padx=5, pady=5)

    def change_admin_password(self):
        # Create change password window
        password_window = tk.Toplevel(self.root)
        password_window.title("Change Admin Password")
        password_window.geometry("400x300")
        password_window.configure(bg='#f8f9fa')
        password_window.resizable(False, False)
        
        title_label = tk.Label(password_window, text="🔑 Change Admin Password", 
                              font=('Arial', 16, 'bold'), bg='#f8f9fa', fg='#2c3e50')
        title_label.pack(pady=20)
        
        # Current password frame
        current_frame = tk.Frame(password_window, bg='#f8f9fa')
        current_frame.pack(fill='x', padx=30, pady=10)
        
        tk.Label(current_frame, text="Current Password:", font=('Arial', 11), bg='#f8f9fa').pack(anchor='w')
        current_password_entry = tk.Entry(current_frame, font=('Arial', 12), show="*", width=25)
        current_password_entry.pack(fill='x', pady=5)
        
        # New password frame
        new_frame = tk.Frame(password_window, bg='#f8f9fa')
        new_frame.pack(fill='x', padx=30, pady=10)
        
        tk.Label(new_frame, text="New Password:", font=('Arial', 11), bg='#f8f9fa').pack(anchor='w')
        new_password_entry = tk.Entry(new_frame, font=('Arial', 12), show="*", width=25)
        new_password_entry.pack(fill='x', pady=5)
        
        # Confirm new password frame
        confirm_frame = tk.Frame(password_window, bg='#f8f9fa')
        confirm_frame.pack(fill='x', padx=30, pady=10)
        
        tk.Label(confirm_frame, text="Confirm New Password:", font=('Arial', 11), bg='#f8f9fa').pack(anchor='w')
        confirm_password_entry = tk.Entry(confirm_frame, font=('Arial', 12), show="*", width=25)
        confirm_password_entry.pack(fill='x', pady=5)
        
        def update_password():
            current = current_password_entry.get().strip()
            new = new_password_entry.get().strip()
            confirm = confirm_password_entry.get().strip()
            
            if not current or not new or not confirm:
                messagebox.showerror("Error", "Please fill in all fields")
                return
                
            if current != self.admin_password:
                messagebox.showerror("Error", "Current password is incorrect")
                current_password_entry.delete(0, tk.END)
                current_password_entry.focus()
                return
                
            if new != confirm:
                messagebox.showerror("Error", "New passwords do not match")
                new_password_entry.delete(0, tk.END)
                confirm_password_entry.delete(0, tk.END)
                new_password_entry.focus()
                return
                
            if len(new) < 4:
                messagebox.showerror("Error", "New password must be at least 4 characters long")
                new_password_entry.delete(0, tk.END)
                confirm_password_entry.delete(0, tk.END)
                new_password_entry.focus()
                return
                
            self.admin_password = new
            self.save_data()
            messagebox.showinfo("Success", "Admin password updated successfully!")
            password_window.destroy()
        
        # Buttons frame
        button_frame = tk.Frame(password_window, bg='#f8f9fa')
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="Update Password", font=('Arial', 12), 
                 bg='#27ae60', fg='white', command=update_password).pack(side='left', padx=5)
        
        tk.Button(button_frame, text="Cancel", font=('Arial', 12), 
                 bg='#95a5a6', fg='white', command=password_window.destroy).pack(side='left', padx=5)

    def upload_candidate_photos(self):
        # Create photo upload window
        upload_window = tk.Toplevel(self.root)
        upload_window.title("Upload Candidate Photos")
        upload_window.geometry("600x500")
        upload_window.configure(bg='#f8f9fa')
        
        title_label = tk.Label(upload_window, text="📷 Upload Candidate Photos", 
                              font=('Arial', 16, 'bold'), bg='#f8f9fa', fg='#2c3e50')
        title_label.pack(pady=15)
        
        instructions = tk.Label(upload_window, 
                               text="Select a candidate and upload their photo.\nPhotos will be saved as 'candidate_id.jpg'",
                               font=('Arial', 11), bg='#f8f9fa', fg='#6c757d')
        instructions.pack(pady=10)
        
        # Candidate selection
        selection_frame = tk.Frame(upload_window, bg='#f8f9fa')
        selection_frame.pack(pady=15, fill='x', padx=20)
        
        tk.Label(selection_frame, text="Select Candidate:", font=('Arial', 11), bg='#f8f9fa').grid(row=0, column=0, padx=5)
        
        candidate_var = tk.StringVar()
        candidate_combobox = ttk.Combobox(selection_frame, textvariable=candidate_var, width=30)
        
        # Populate candidates
        candidates_list = []
        for category, candidates in self.categories.items():
            for candidate in candidates:
                candidates_list.append(f"{candidate['id']} - {candidate['name']} ({category})")
        
        candidate_combobox['values'] = candidates_list
        candidate_combobox.grid(row=0, column=1, padx=5)
        
        def upload_photo():
            selected = candidate_var.get()
            if not selected:
                messagebox.showerror("Error", "Please select a candidate")
                return
                
            # Extract candidate ID
            candidate_id = int(selected.split(' - ')[0])
            
            # Open file dialog
            file_path = filedialog.askopenfilename(
                title="Select Candidate Photo",
                filetypes=[("Image files", "*.jpg *.jpeg *.png *.gif *.bmp")]
            )
            
            if file_path:
                try:
                    # Save photo with candidate ID
                    save_path = f"candidate_photos/{candidate_id}.jpg"
                    
                    # Convert and save image
                    image = Image.open(file_path)
                    image = image.resize((150, 150), Image.Resampling.LANCZOS)
                    image.save(save_path, "JPEG")
                    
                    messagebox.showinfo("Success", f"Photo uploaded successfully for candidate {candidate_id}!")
                    
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to upload photo: {str(e)}")
        
        upload_btn = tk.Button(selection_frame, text="Upload Photo", font=('Arial', 11), 
                              bg='#3498db', fg='white', command=upload_photo)
        upload_btn.grid(row=0, column=2, padx=5)
        
        # Preview frame
        preview_frame = tk.Frame(upload_window, bg='#f8f9fa')
        preview_frame.pack(pady=20, fill='both', expand=True, padx=20)
        
        tk.Label(preview_frame, text="Photo Preview:", font=('Arial', 11, 'bold'), bg='#f8f9fa').pack()
        
        preview_label = tk.Label(preview_frame, image=self.default_photo, bg='white', relief='solid', bd=1)
        preview_label.pack(pady=10)
        
        def show_preview():
            selected = candidate_var.get()
            if selected:
                candidate_id = int(selected.split(' - ')[0])
                # Find candidate
                for category_candidates in self.categories.values():
                    for candidate in category_candidates:
                        if candidate['id'] == candidate_id:
                            photo = self.load_candidate_photo(candidate)
                            preview_label.config(image=photo)
                            preview_label.image = photo
                            break
        
        preview_btn = tk.Button(preview_frame, text="Show Preview", font=('Arial', 10), 
                               bg='#2ecc71', fg='white', command=show_preview)
        preview_btn.pack(pady=5)

    def manage_candidates(self):
        # Create candidate management window
        manage_window = tk.Toplevel(self.root)
        manage_window.title("Manage Candidates")
        manage_window.geometry("900x700")
        manage_window.configure(bg='#f8f9fa')
        
        # Title
        title_label = tk.Label(manage_window, text="👥 Candidate Management", 
                              font=('Arial', 18, 'bold'), bg='#f8f9fa', fg='#2c3e50')
        title_label.pack(pady=15)
        
        # Main container
        main_frame = tk.Frame(manage_window, bg='#f8f9fa')
        main_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Left side - Candidate List
        left_frame = tk.Frame(main_frame, bg='#f8f9fa')
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 10))
        
        # Search and filter
        search_frame = tk.Frame(left_frame, bg='#f8f9fa')
        search_frame.pack(fill='x', pady=(0, 10))
        
        tk.Label(search_frame, text="Search:", font=('Arial', 11), bg='#f8f9fa').pack(side='left', padx=(0, 5))
        
        search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=search_var, font=('Arial', 11), width=20)
        search_entry.pack(side='left', padx=5)
        
        tk.Label(search_frame, text="Category:", font=('Arial', 11), bg='#f8f9fa').pack(side='left', padx=(20, 5))
        
        category_var = tk.StringVar(value="All Categories")
        category_combobox = ttk.Combobox(search_frame, textvariable=category_var, width=15)
        category_combobox['values'] = ["All Categories"] + list(self.categories.keys())
        category_combobox.pack(side='left', padx=5)
        
        # Candidate list with scrollbar
        list_frame = tk.Frame(left_frame, bg='#f8f9fa')
        list_frame.pack(fill='both', expand=True)
        
        # Treeview for candidate list
        columns = ('ID', 'Name', 'Category', 'Votes', 'Details')
        tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        # Define headings
        tree.heading('ID', text='ID')
        tree.heading('Name', text='Name')
        tree.heading('Category', text='Category')
        tree.heading('Votes', text='Votes')
        tree.heading('Details', text='Details')
        
        # Define column widths
        tree.column('ID', width=60)
        tree.column('Name', width=150)
        tree.column('Category', width=120)
        tree.column('Votes', width=80)
        tree.column('Details', width=200)
        
        # Scrollbar for treeview
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Right side - Edit Form
        right_frame = tk.Frame(main_frame, bg='#f8f9fa', width=300)
        right_frame.pack(side='right', fill='y', padx=(10, 0))
        right_frame.pack_propagate(False)
        
        form_title = tk.Label(right_frame, text="Edit Candidate", 
                             font=('Arial', 14, 'bold'), bg='#f8f9fa', fg='#2c3e50')
        form_title.pack(pady=(0, 15))
        
        # Form fields
        form_frame = tk.Frame(right_frame, bg='#f8f9fa')
        form_frame.pack(fill='x', padx=10)
        
        # ID (readonly)
        tk.Label(form_frame, text="Candidate ID:", font=('Arial', 10, 'bold'), bg='#f8f9fa').grid(row=0, column=0, sticky='w', pady=5)
        id_var = tk.StringVar()
        id_entry = tk.Entry(form_frame, textvariable=id_var, font=('Arial', 10), state='readonly')
        id_entry.grid(row=0, column=1, sticky='ew', pady=5, padx=(5, 0))
        
        # Name
        tk.Label(form_frame, text="Name:", font=('Arial', 10), bg='#f8f9fa').grid(row=1, column=0, sticky='w', pady=5)
        name_var = tk.StringVar()
        name_entry = tk.Entry(form_frame, textvariable=name_var, font=('Arial', 10))
        name_entry.grid(row=1, column=1, sticky='ew', pady=5, padx=(5, 0))
        
        # Category
        tk.Label(form_frame, text="Category:", font=('Arial', 10), bg='#f8f9fa').grid(row=2, column=0, sticky='w', pady=5)
        edit_category_var = tk.StringVar()
        edit_category_combobox = ttk.Combobox(form_frame, textvariable=edit_category_var, font=('Arial', 10))
        edit_category_combobox['values'] = list(self.categories.keys())
        edit_category_combobox.grid(row=2, column=1, sticky='ew', pady=5, padx=(5, 0))
        
        # Details
        tk.Label(form_frame, text="Details:", font=('Arial', 10), bg='#f8f9fa').grid(row=3, column=0, sticky='nw', pady=5)
        details_text = tk.Text(form_frame, font=('Arial', 10), height=4, width=25)
        details_text.grid(row=3, column=1, sticky='ew', pady=5, padx=(5, 0))
        
        # Votes
        tk.Label(form_frame, text="Votes:", font=('Arial', 10), bg='#f8f9fa').grid(row=4, column=0, sticky='w', pady=5)
        votes_var = tk.StringVar()
        votes_entry = tk.Entry(form_frame, textvariable=votes_var, font=('Arial', 10))
        votes_entry.grid(row=4, column=1, sticky='ew', pady=5, padx=(5, 0))
        
        # Configure grid weights
        form_frame.columnconfigure(1, weight=1)
        
        # Photo preview
        photo_frame = tk.Frame(right_frame, bg='#f8f9fa')
        photo_frame.pack(pady=15)
        
        photo_label = tk.Label(photo_frame, image=self.default_photo, bg='white', relief='solid', bd=2)
        photo_label.pack(pady=10)
        
        # Form buttons
        button_frame = tk.Frame(right_frame, bg='#f8f9fa')
        button_frame.pack(fill='x', pady=10)
        
        def update_candidate():
            selected = tree.selection()
            if not selected:
                messagebox.showerror("Error", "Please select a candidate to update")
                return
            
            candidate_id = int(id_var.get())
            new_name = name_var.get().strip()
            new_category = edit_category_var.get()
            new_details = details_text.get("1.0", tk.END).strip()
            
            if not new_name:
                messagebox.showerror("Error", "Candidate name cannot be empty")
                return
            
            if not new_category:
                messagebox.showerror("Error", "Please select a category")
                return
            
            # Find and update candidate
            for category, candidates in self.categories.items():
                for candidate in candidates:
                    if candidate['id'] == candidate_id:
                        # Remove from old category if category changed
                        if category != new_category:
                            self.categories[category] = [c for c in candidates if c['id'] != candidate_id]
                            candidate['category'] = new_category
                            self.categories[new_category].append(candidate)
                        
                        # Update candidate details
                        candidate['name'] = new_name
                        candidate['details'] = new_details
                        
                        # Update votes if changed
                        try:
                            new_votes = int(votes_var.get())
                            candidate['votes'] = new_votes
                        except ValueError:
                            messagebox.showerror("Error", "Votes must be a number")
                            return
                        
                        break
            
            self.save_data()
            refresh_candidate_list()
            messagebox.showinfo("Success", "Candidate updated successfully!")
        
        def delete_candidate():
            selected = tree.selection()
            if not selected:
                messagebox.showerror("Error", "Please select a candidate to delete")
                return
            
            candidate_id = int(id_var.get())
            candidate_name = name_var.get()
            
            if not messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete candidate:\n{candidate_name}?"):
                return
            
            # Find and remove candidate
            for category, candidates in self.categories.items():
                self.categories[category] = [c for c in candidates if c['id'] != candidate_id]
            
            self.save_data()
            refresh_candidate_list()
            clear_form()
            messagebox.showinfo("Success", "Candidate deleted successfully!")
        
        def add_candidate():
            # Create add candidate window
            add_window = tk.Toplevel(manage_window)
            add_window.title("Add New Candidate")
            add_window.geometry("400x400")
            add_window.configure(bg='#f8f9fa')
            
            tk.Label(add_window, text="Add New Candidate", font=('Arial', 16, 'bold'), 
                    bg='#f8f9fa', fg='#2c3e50').pack(pady=15)
            
            add_frame = tk.Frame(add_window, bg='#f8f9fa')
            add_frame.pack(fill='both', expand=True, padx=20)
            
            # Form fields
            tk.Label(add_frame, text="Name:*", font=('Arial', 11), bg='#f8f9fa').grid(row=0, column=0, sticky='w', pady=8)
            new_name_var = tk.StringVar()
            new_name_entry = tk.Entry(add_frame, textvariable=new_name_var, font=('Arial', 11))
            new_name_entry.grid(row=0, column=1, sticky='ew', pady=8, padx=(10, 0))
            
            tk.Label(add_frame, text="Category:*", font=('Arial', 11), bg='#f8f9fa').grid(row=1, column=0, sticky='w', pady=8)
            new_category_var = tk.StringVar()
            new_category_combobox = ttk.Combobox(add_frame, textvariable=new_category_var, font=('Arial', 11))
            new_category_combobox['values'] = list(self.categories.keys())
            new_category_combobox.grid(row=1, column=1, sticky='ew', pady=8, padx=(10, 0))
            
            tk.Label(add_frame, text="Details:", font=('Arial', 11), bg='#f8f9fa').grid(row=2, column=0, sticky='nw', pady=8)
            new_details_text = tk.Text(add_frame, font=('Arial', 11), height=4, width=25)
            new_details_text.grid(row=2, column=1, sticky='ew', pady=8, padx=(10, 0))
            
            add_frame.columnconfigure(1, weight=1)
            
            def save_new_candidate():
                name = new_name_var.get().strip()
                category = new_category_var.get()
                details = new_details_text.get("1.0", tk.END).strip()
                
                if not name:
                    messagebox.showerror("Error", "Candidate name is required")
                    return
                
                if not category:
                    messagebox.showerror("Error", "Category is required")
                    return
                
                # Generate new ID
                all_ids = [c['id'] for category_candidates in self.categories.values() for c in category_candidates]
                new_id = max(all_ids) + 1 if all_ids else 1
                
                # Create new candidate with DEFAULT IMAGE
                new_candidate = {
                    'id': new_id,
                    'name': name,
                    'votes': 0,
                    'image': 'default.jpg',  # Always use default image for new candidates
                    'details': details
                }
                
                # Add to category
                self.categories[category].append(new_candidate)
                self.save_data()
                
                messagebox.showinfo("Success", f"New candidate added successfully!\nCandidate ID: {new_id}")
                add_window.destroy()
                refresh_candidate_list()
            
            button_frame = tk.Frame(add_window, bg='#f8f9fa')
            button_frame.pack(pady=20)
            
            tk.Button(button_frame, text="Save Candidate", font=('Arial', 11), 
                     bg='#27ae60', fg='white', command=save_new_candidate).pack(side='left', padx=5)
            tk.Button(button_frame, text="Cancel", font=('Arial', 11), 
                     bg='#95a5a6', fg='white', command=add_window.destroy).pack(side='left', padx=5)
        
        def clear_form():
            id_var.set("")
            name_var.set("")
            edit_category_var.set("")
            details_text.delete("1.0", tk.END)
            votes_var.set("")
            photo_label.config(image=self.default_photo)
            photo_label.image = self.default_photo
        
        def on_candidate_select(event):
            selected = tree.selection()
            if selected:
                item = tree.item(selected[0])
                values = item['values']
                
                # Fill form with candidate data
                id_var.set(values[0])
                name_var.set(values[1])
                edit_category_var.set(values[2])
                votes_var.set(values[3])
                details_text.delete("1.0", tk.END)
                details_text.insert("1.0", values[4])
                
                # Load candidate photo
                candidate_id = int(values[0])
                for category_candidates in self.categories.values():
                    for candidate in category_candidates:
                        if candidate['id'] == candidate_id:
                            photo = self.load_candidate_photo(candidate)
                            photo_label.config(image=photo)
                            photo_label.image = photo
                            break
        
        def refresh_candidate_list():
            # Clear existing items
            for item in tree.get_children():
                tree.delete(item)
            
            search_term = search_var.get().lower()
            selected_category = category_var.get()
            
            # Populate treeview
            for category, candidates in self.categories.items():
                if selected_category != "All Categories" and category != selected_category:
                    continue
                
                for candidate in candidates:
                    if (search_term in candidate['name'].lower() or 
                        search_term in candidate['details'].lower() or 
                        search_term in str(candidate['id'])):
                        
                        tree.insert('', 'end', values=(
                            candidate['id'],
                            candidate['name'],
                            category,
                            candidate['votes'],
                            candidate['details']
                        ))
        
        # Bind events
        tree.bind('<<TreeviewSelect>>', on_candidate_select)
        search_var.trace('w', lambda *args: refresh_candidate_list())
        category_var.trace('w', lambda *args: refresh_candidate_list())
        
        # Form buttons
        update_btn = tk.Button(button_frame, text="Update Candidate", font=('Arial', 11), 
                              bg='#3498db', fg='white', command=update_candidate)
        update_btn.pack(fill='x', pady=5)
        
        delete_btn = tk.Button(button_frame, text="Delete Candidate", font=('Arial', 11), 
                              bg='#e74c3c', fg='white', command=delete_candidate)
        delete_btn.pack(fill='x', pady=5)
        
        add_btn = tk.Button(button_frame, text="Add New Candidate", font=('Arial', 11), 
                           bg='#2ecc71', fg='white', command=add_candidate)
        add_btn.pack(fill='x', pady=5)
        
        clear_btn = tk.Button(button_frame, text="Clear Form", font=('Arial', 11), 
                             bg='#95a5a6', fg='white', command=clear_form)
        clear_btn.pack(fill='x', pady=5)
        
        # Bottom buttons
        bottom_frame = tk.Frame(manage_window, bg='#f8f9fa')
        bottom_frame.pack(fill='x', pady=10)
        
        tk.Button(bottom_frame, text="Refresh List", font=('Arial', 11), 
                 bg='#f39c12', fg='white', command=refresh_candidate_list).pack(side='left', padx=5)
        
        tk.Button(bottom_frame, text="Close", font=('Arial', 11), 
                 bg='#7f8c8d', fg='white', command=manage_window.destroy).pack(side='right', padx=5)
        
        # Initial population
        refresh_candidate_list()

    def show_detailed_results(self):
        # Create results window
        results_window = tk.Toplevel(self.root)
        results_window.title("Detailed Election Results")
        results_window.geometry("1000x700")
        results_window.configure(bg='#f8f9fa')
        
        # Create notebook for categories
        notebook = ttk.Notebook(results_window)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        for category, candidates in self.categories.items():
            category_frame = ttk.Frame(notebook)
            notebook.add(category_frame, text=category)
            
            # Create results table
            sorted_candidates = sorted(candidates, key=lambda x: x['votes'], reverse=True)
            
            # Table header
            header_frame = tk.Frame(category_frame, bg='#3498db')
            header_frame.pack(fill='x', padx=10, pady=5)
            
            headers = ["Rank", "Candidate Name", "Votes", "Percentage"]
            for i, header in enumerate(headers):
                label = tk.Label(header_frame, text=header, font=('Arial', 12, 'bold'), 
                                bg='#3498db', fg='white', width=20)
                label.grid(row=0, column=i, padx=2, pady=5, sticky='ew')
            
            # Table content
            for idx, candidate in enumerate(sorted_candidates, 1):
                row_frame = tk.Frame(category_frame, bg='#f8f9fa' if idx % 2 == 0 else '#e9ecef')
                row_frame.pack(fill='x', padx=10, pady=2)
                
                total_votes = sum(c['votes'] for c in candidates)
                percentage = (candidate['votes'] / total_votes * 100) if total_votes > 0 else 0
                
                # Rank with medal emoji
                rank_text = f"{idx} {'🥇' if idx == 1 else '🥈' if idx == 2 else '🥉' if idx == 3 else ''}"
                rank_label = tk.Label(row_frame, text=rank_text, font=('Arial', 11, 'bold'), 
                                     bg=row_frame['bg'], width=20)
                rank_label.grid(row=0, column=0, padx=2, pady=3)
                
                name_label = tk.Label(row_frame, text=candidate['name'], font=('Arial', 11), 
                                     bg=row_frame['bg'], width=20)
                name_label.grid(row=0, column=1, padx=2, pady=3)
                
                votes_label = tk.Label(row_frame, text=str(candidate['votes']), font=('Arial', 11), 
                                      bg=row_frame['bg'], width=20)
                votes_label.grid(row=0, column=2, padx=2, pady=3)
                
                percentage_label = tk.Label(row_frame, text=f"{percentage:.1f}%", font=('Arial', 11), 
                                           bg=row_frame['bg'], width=20)
                percentage_label.grid(row=0, column=3, padx=2, pady=3)

    def export_results(self):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"election_results_{timestamp}.txt"
        
        with open(filename, 'w') as f:
            f.write("STUDENT ELECTION RESULTS\n")
            f.write("=======================\n\n")
            f.write(f"Total Votes: {self.total_votes}\n")
            f.write(f"Unique Voters: {len(self.voters)}\n")
            f.write(f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            for category, candidates in self.categories.items():
                f.write(f"{category.upper()} CATEGORY\n")
                f.write("-" * 40 + "\n")
                sorted_candidates = sorted(candidates, key=lambda x: x['votes'], reverse=True)
                
                for idx, candidate in enumerate(sorted_candidates, 1):
                    total_votes = sum(c['votes'] for c in candidates)
                    percentage = (candidate['votes'] / total_votes * 100) if total_votes > 0 else 0
                    f.write(f"{idx}. {candidate['name']} - {candidate['votes']} votes ({percentage:.1f}%)\n")
                f.write("\n")
        
        messagebox.showinfo("Export Successful", f"Results exported to {filename}")

    def reset_election(self):
        if messagebox.askyesno("Confirm Reset", "Are you sure you want to reset the election? All data will be lost."):
            # Reset all data
            for candidate in self.all_candidates:
                candidate['votes'] = 0
            self.voters.clear()
            self.total_votes = 0
            self.current_voter_selections = {}
            
            self.save_data()
            messagebox.showinfo("Reset Complete", "Election has been reset successfully!")
            self.create_admin_screen()

    def start_category_voting(self):
        self.create_student_verification_screen()

    def create_student_verification_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()
            
        verify_frame = tk.Frame(self.root, bg='#f8f9fa')
        verify_frame.pack(expand=True, fill='both', padx=40, pady=40)
        
        # Title
        title_label = tk.Label(verify_frame, text="🎫 Student Verification", 
                              font=('Arial', 24, 'bold'), bg='#f8f9fa', fg='#2c3e50')
        title_label.pack(pady=20)
        
        # Instructions
        instructions = tk.Label(verify_frame, 
                               text="Please enter your Student ID to start voting",
                               font=('Arial', 14), bg='#f8f9fa', fg='#6c757d')
        instructions.pack(pady=10)
        
        # ID Input Frame
        input_frame = tk.Frame(verify_frame, bg='#f8f9fa')
        input_frame.pack(pady=30)
        
        id_label = tk.Label(input_frame, text="Student ID:", 
                           font=('Arial', 16), bg='#f8f9fa')
        id_label.grid(row=0, column=0, padx=10, pady=10)
        
        self.id_entry = tk.Entry(input_frame, font=('Arial', 16), width=20)
        self.id_entry.grid(row=0, column=1, padx=10, pady=10)
        
        verify_btn = tk.Button(input_frame, text="Verify & Start Voting", font=('Arial', 14), 
                              bg='#28a745', fg='white', padx=20,
                              command=self.verify_and_start_voting)
        verify_btn.grid(row=0, column=2, padx=10, pady=10)
        
        # Back button
        back_btn = tk.Button(verify_frame, text="← Back to Main", font=('Arial', 12), 
                            bg='#6c757d', fg='white', command=self.create_welcome_screen)
        back_btn.pack(pady=20)

    def verify_and_start_voting(self):
        student_id = self.id_entry.get().strip()
        
        if not student_id:
            messagebox.showerror("Error", "Please enter your Student ID")
            return
            
        if student_id in self.voters:
            messagebox.showerror("Already Voted", "This student has already cast their vote!")
            return
        
        self.current_student_id = student_id
        self.current_voter_selections = {}
        self.current_category_index = 0
        
        # Start category-wise voting
        self.show_category_screen()

    def show_category_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()
            
        # Main container
        main_frame = tk.Frame(self.root, bg='#f8f9fa')
        main_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Get current category
        category_names = list(self.categories.keys())
        current_category = category_names[self.current_category_index]
        candidates = self.categories[current_category]
        
        # Progress section - TOP
        progress_frame = tk.Frame(main_frame, bg='#f8f9fa')
        progress_frame.pack(pady=5, fill='x')
        
        progress_text = f"Category {self.current_category_index + 1} of {len(category_names)}: {current_category}"
        progress_label = tk.Label(progress_frame, text=progress_text, 
                                 font=('Arial', 14, 'bold'), bg='#f8f9fa', fg='#495057')
        progress_label.pack()
        
        # Progress bar
        progress_percent = ((self.current_category_index + 1) / len(category_names)) * 100
        progress_bar = ttk.Progressbar(progress_frame, orient='horizontal', 
                                     length=600, mode='determinate',
                                     maximum=len(category_names))
        progress_bar['value'] = self.current_category_index + 1
        progress_bar.pack(pady=5)
        
        # Category Title
        color = self.get_category_color(current_category)
        category_title = tk.Label(main_frame, text=f"🏅 {current_category} Category", 
                                 font=('Arial', 22, 'bold'), bg=color, fg='white',
                                 padx=20, pady=12, relief='raised', bd=3)
        category_title.pack(pady=10, fill='x')
        
        # Instructions
        instructions = tk.Label(main_frame, 
                               text="Click the 'SELECT' button below candidate photo to vote for them",
                               font=('Arial', 12), bg='#f8f9fa', fg='#6c757d')
        instructions.pack(pady=5)
        
        # FIXED: IMPROVED HORIZONTAL SCROLLING CONTAINER
        candidates_container = tk.Frame(main_frame, bg='#f8f9fa')
        candidates_container.pack(pady=15, fill='both', expand=True)
        
        # Create a canvas with proper horizontal scrolling
        canvas = tk.Canvas(candidates_container, bg='#f8f9fa', highlightthickness=0)
        scrollbar = ttk.Scrollbar(candidates_container, orient="horizontal", command=canvas.xview)
        
        # Configure canvas
        canvas.configure(xscrollcommand=scrollbar.set)
        
        # Create scrollable frame
        scrollable_frame = tk.Frame(canvas, bg='#f8f9fa')
        
        # Bind the scrollable frame to configure event
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        # Create window in canvas for scrollable frame
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        
        # Pack canvas and scrollbar
        canvas.pack(side="top", fill="both", expand=True)
        scrollbar.pack(side="bottom", fill="x")
        
        # FIXED: Create EQUAL-SIZED candidate cards that are PROPERLY VISIBLE
        for i, candidate in enumerate(candidates):
            candidate_card = self.create_candidate_card(scrollable_frame, candidate, current_category)
            candidate_card.grid(row=0, column=i, padx=15, pady=10, sticky='nsew')
        
        # Configure grid weights for proper scrolling
        for i in range(len(candidates)):
            scrollable_frame.columnconfigure(i, weight=1)
        
        # Manual navigation buttons
        nav_frame = tk.Frame(main_frame, bg='#f8f9fa')
        nav_frame.pack(pady=20)
        
        if self.current_category_index > 0:
            back_btn = tk.Button(nav_frame, text="← Previous Category", font=('Arial', 12), 
                                bg='#6c757d', fg='white', padx=15,
                                command=self.previous_category)
            back_btn.grid(row=0, column=0, padx=5)
        
        # Show submit button only on last category
        if self.current_category_index == len(category_names) - 1:
            submit_btn = tk.Button(nav_frame, text="✅ Submit All Votes", font=('Arial', 14, 'bold'), 
                                  bg='#28a745', fg='white', padx=20, pady=5,
                                  command=self.submit_all_votes)
            submit_btn.grid(row=0, column=1, padx=5)

    def create_candidate_card(self, parent, candidate, category):
        # FIXED: SIMPLIFIED CANDIDATE CARD - NO FIXED SIZING, ALL CONTENT VISIBLE
        card = tk.Frame(parent, bg='white', relief='raised', bd=2)
        
        # PHOTO FRAME
        photo_frame = tk.Frame(card, bg='white', relief='solid', bd=1)
        photo_frame.pack(pady=10, padx=10, fill='x')
        
        # Load candidate photo
        photo = self.load_candidate_photo(candidate)
        photo_label = tk.Label(photo_frame, image=photo, bg='white')
        photo_label.image = photo  # Keep reference
        photo_label.pack(pady=5)
        
        # Photo frame label
        photo_text = tk.Label(photo_frame, text="Candidate Photo", 
                             font=('Arial', 9), bg='white', fg='#666666')
        photo_text.pack(pady=(0, 5))
        
        # Candidate info
        info_frame = tk.Frame(card, bg='white')
        info_frame.pack(fill='both', expand=True, padx=15, pady=5)
        
        name_label = tk.Label(info_frame, text=candidate['name'], 
                             font=('Arial', 14, 'bold'), bg='white', fg='#2c3e50',
                             wraplength=200)
        name_label.pack(pady=5)
        
        details_label = tk.Label(info_frame, text=candidate['details'], 
                                font=('Arial', 11), bg='white', fg='#7f8c8d',
                                wraplength=200)
        details_label.pack(pady=2)
        
        id_label = tk.Label(info_frame, text=f"Candidate ID: {candidate['id']}", 
                           font=('Arial', 9), bg='white', fg='#95a5a6')
        id_label.pack(pady=2)
        
        # ✅ SELECT BUTTON - NOW PROPERLY VISIBLE AT BOTTOM
        select_btn_frame = tk.Frame(card, bg='white')
        select_btn_frame.pack(fill='x', padx=20, pady=15)
        
        select_btn = tk.Button(select_btn_frame, text="SELECT", 
                              font=('Arial', 14, 'bold'), 
                              bg='#27ae60', fg='white', 
                              width=12, height=1,
                              relief='raised', bd=3,
                              command=lambda: self.select_candidate(category, candidate))
        select_btn.pack(fill='x', pady=5)
        
        # Button hover effects
        def on_enter(e):
            select_btn.config(bg='#2ecc71', relief='sunken')
        
        def on_leave(e):
            select_btn.config(bg='#27ae60', relief='raised')
        
        select_btn.bind("<Enter>", on_enter)
        select_btn.bind("<Leave>", on_leave)
        
        return card

    def select_candidate(self, category, candidate):
        # Store selection for this category
        self.current_voter_selections[category] = candidate
        
        # Show confirmation message
        messagebox.showinfo("Selection Confirmed", 
                          f"You have selected {candidate['name']} for {category} category!\n\n"
                          f"Automatically moving to next category...")
                
        # Auto-advance to next category
        self.root.after(1000, self.auto_next_category)

    def auto_next_category(self):
        if self.current_category_index < len(self.categories) - 1:
            self.current_category_index += 1
            self.show_category_screen()
        else:
            # If last category, show submit option
            self.show_category_screen()

    def previous_category(self):
        if self.current_category_index > 0:
            self.current_category_index -= 1
            self.show_category_screen()

    def submit_all_votes(self):
        # Verify all categories have selections
        missing_categories = []
        for category in self.categories.keys():
            if category not in self.current_voter_selections:
                missing_categories.append(category)
        
        if missing_categories:
            messagebox.showerror("Incomplete Voting", 
                               f"Please select candidates from these categories:\n" + "\n".join(missing_categories))
            return
        
        # Confirm submission
        confirmation_text = "Your final selections:\n\n"
        for category, candidate in self.current_voter_selections.items():
            confirmation_text += f"• {category}: {candidate['name']}\n"
        
        confirmation_text += "\nAre you sure you want to submit your votes?"
        
        if messagebox.askyesno("Confirm Votes", confirmation_text):
            # Record votes
            for candidate in self.current_voter_selections.values():
                candidate['votes'] += 1
            
            self.voters.add(self.current_student_id)
            self.total_votes += 1
            
            # Save data
            self.save_data()
            
            # Show success message
            messagebox.showinfo("Votes Submitted", 
                              "🎉 Your votes have been successfully recorded!\n\n"
                              "Thank you for participating in the election.")
            
            # Return to welcome screen
            self.create_welcome_screen()

    def get_category_color(self, category):
        colors = {
            "Sports": "#e74c3c",      # Red
            "Academic": "#3498db",    # Blue
            "Cultural": "#9b59b6",    # Purple
            "Leadership": "#2ecc71",  # Green
            "English Leader": "#1abc9c",  # Teal
            "Assamese Leader": "#f39c12",  # Orange
            "Social Service Leader": "#d35400",  # Dark Orange
            "Arts": "#8e44ad",        # Dark Purple
            "Science": "#27ae60",     # Dark Green
            "Debate": "#c0392b",      # Dark Red
            "Environment": "#16a085",  # Dark Teal
            "Media": "#2980b9",       # Dark Blue
            "Technology": "#2c3e50",  # Dark Gray
            "Community": "#7f8c8d"    # Gray
        }
        return colors.get(category, "#95a5a6")

    def save_data(self):
        data = {
            'categories': self.categories,
            'voters': list(self.voters),
            'total_votes': self.total_votes,
            'admin_password': self.admin_password,
            'master_key': self.master_key,
            'master_key_used': self.master_key_used
        }
        os.makedirs('data', exist_ok=True)
        with open('data/election_data.json', 'w') as f:
            json.dump(data, f)

    def load_data(self):
        try:
            with open('data/election_data.json', 'r') as f:
                data = json.load(f)
                self.categories = data['categories']
                self.voters = set(data['voters'])
                self.total_votes = data['total_votes']
                self.admin_password = data.get('admin_password', 'admin123')
                self.master_key = data.get('master_key', '')
                self.master_key_used = data.get('master_key_used', False)
                
                # Rebuild all_candidates
                self.all_candidates = []
                for category_candidates in self.categories.values():
                    self.all_candidates.extend(category_candidates)
        except FileNotFoundError:
            pass

# Main application
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentVotingSystem(root)
    root.mainloop()