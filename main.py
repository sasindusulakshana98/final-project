import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import sqlite3


class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("1000x620")
        self.root.configure(bg="#f0f2f5")
        self.root.resizable(False, False)


        self.db_init()


        self.login_screen()

    def db_init(self):
        self.conn = sqlite3.connect("students.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id TEXT PRIMARY KEY,
                name TEXT,
                email TEXT,
                course TEXT
            )
        """)
        self.conn.commit()

    # --- 1. Login Screen ---
    def login_screen(self):
        self.login_frame = tk.Frame(self.root, bg="white", bd=2, relief=tk.RIDGE)
        self.login_frame.place(x=320, y=120, width=360, height=340)

        tk.Label(self.login_frame, text="System Login", font=("Arial", 18, "bold"), bg="white", fg="#1877f2").pack(
            pady=20)

        tk.Label(self.login_frame, text="Username:", font=("Arial", 11), bg="white").pack(anchor="w", padx=40, pady=5)
        self.user_entry = tk.Entry(self.login_frame, font=("Arial", 11), bd=2, relief=tk.GROOVE)
        self.user_entry.pack(fill=tk.X, padx=40, pady=5)
        self.user_entry.insert(0, "admin")

        tk.Label(self.login_frame, text="Password:", font=("Arial", 11), bg="white").pack(anchor="w", padx=40, pady=5)
        self.pass_entry = tk.Entry(self.login_frame, font=("Arial", 11), bd=2, relief=tk.GROOVE, show="*")
        self.pass_entry.pack(fill=tk.X, padx=40, pady=5)
        self.pass_entry.insert(0, "1234")  # default password

        tk.Button(self.login_frame, text="Login", command=self.validate_login, bg="#1877f2", fg="white",
                  font=("Arial", 12, "bold"), bd=0, cursor="hand2", height=1).pack(fill=tk.X, padx=40, pady=25)

    def validate_login(self):
        username = self.user_entry.get()
        password = self.pass_entry.get()

        if username == "admin" and password == "1234":
            self.login_frame.destroy()
            self.main_dashboard()
        else:
            messagebox.showerror("Error", "Invalid Username or Password!")

    # --- 2. Main Dashboard UI ---
    def main_dashboard(self):
        # Header Title
        title = tk.Label(self.root, text="Student Management System", font=("Arial", 22, "bold"), bg="#1877f2",
                         fg="white", pady=12)
        title.pack(fill=tk.X)

        # Variables
        self.id_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.email_var = tk.StringVar()
        self.course_var = tk.StringVar()
        self.search_by = tk.StringVar()
        self.search_txt = tk.StringVar()

        # Left Frame: Manage Panel
        left_frame = tk.Frame(self.root, bg="white", bd=2, relief=tk.RIDGE)
        left_frame.place(x=20, y=90, width=340, height=500)

        tk.Label(left_frame, text="Manage Students", font=("Arial", 14, "bold"), bg="white", fg="#333").grid(row=0,
                                                                                                             columnspan=2,
                                                                                                             pady=15)

        tk.Label(left_frame, text="Student ID:", font=("Arial", 11), bg="white").grid(row=1, column=0, sticky="w",
                                                                                      padx=15, pady=12)
        tk.Entry(left_frame, textvariable=self.id_var, font=("Arial", 11), bd=2, relief=tk.GROOVE).grid(row=1, column=1,
                                                                                                        padx=15,
                                                                                                        pady=12)

        tk.Label(left_frame, text="Name:", font=("Arial", 11), bg="white").grid(row=2, column=0, sticky="w", padx=15,
                                                                                pady=12)
        tk.Entry(left_frame, textvariable=self.name_var, font=("Arial", 11), bd=2, relief=tk.GROOVE).grid(row=2,
                                                                                                          column=1,
                                                                                                          padx=15,
                                                                                                          pady=12)

        tk.Label(left_frame, text="Email:", font=("Arial", 11), bg="white").grid(row=3, column=0, sticky="w", padx=15,
                                                                                 pady=12)
        tk.Entry(left_frame, textvariable=self.email_var, font=("Arial", 11), bd=2, relief=tk.GROOVE).grid(row=3,
                                                                                                           column=1,
                                                                                                           padx=15,
                                                                                                           pady=12)

        tk.Label(left_frame, text="Course:", font=("Arial", 11), bg="white").grid(row=4, column=0, sticky="w", padx=15,
                                                                                  pady=12)
        tk.Entry(left_frame, textvariable=self.course_var, font=("Arial", 11), bd=2, relief=tk.GROOVE).grid(row=4,
                                                                                                            column=1,
                                                                                                            padx=15,
                                                                                                            pady=12)

        # Action Buttons
        btn_frame = tk.Frame(left_frame, bg="white")
        btn_frame.grid(row=5, columnspan=2, pady=25)

        tk.Button(btn_frame, text="Add", command=self.add_student, bg="#2ecc71", fg="white", font=("Arial", 10, "bold"),
                  width=7, bd=0, cursor="hand2").grid(row=0, column=0, padx=4)
        tk.Button(btn_frame, text="Update", command=self.update_student, bg="#f39c12", fg="white",
                  font=("Arial", 10, "bold"), width=7, bd=0, cursor="hand2").grid(row=0, column=1, padx=4)
        tk.Button(btn_frame, text="Delete", command=self.delete_student, bg="#e74c3c", fg="white",
                  font=("Arial", 10, "bold"), width=7, bd=0, cursor="hand2").grid(row=0, column=2, padx=4)
        tk.Button(btn_frame, text="Clear", command=self.clear_fields, bg="#7f8c8d", fg="white",
                  font=("Arial", 10, "bold"), width=7, bd=0, cursor="hand2").grid(row=0, column=3, padx=4)

        # Right Frame: View & Search Panel
        right_frame = tk.Frame(self.root, bg="white", bd=2, relief=tk.RIDGE)
        right_frame.place(x=380, y=90, width=600, height=500)

        # --- Search Bar Area ---
        search_frame = tk.Frame(right_frame, bg="white")
        search_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=15)

        tk.Label(search_frame, text="Search By:", font=("Arial", 11, "bold"), bg="white").grid(row=0, column=0, padx=5,
                                                                                               sticky="w")

        search_combo = ttk.Combobox(search_frame, textvariable=self.search_by, font=("Arial", 10), width=10,
                                    state="readonly")
        search_combo['values'] = ("id", "name")
        search_combo.grid(row=0, column=1, padx=5)
        search_combo.current(0)

        tk.Entry(search_frame, textvariable=self.search_txt, font=("Arial", 11), width=18, bd=2, relief=tk.GROOVE).grid(
            row=0, column=2, padx=5)

        tk.Button(search_frame, text="Search", command=self.search_data, bg="#1877f2", fg="white",
                  font=("Arial", 9, "bold"), width=8, bd=0, cursor="hand2").grid(row=0, column=3, padx=4)
        tk.Button(search_frame, text="Show All", command=self.fetch_data, bg="#2c3e50", fg="white",
                  font=("Arial", 9, "bold"), width=8, bd=0, cursor="hand2").grid(row=0, column=4, padx=4)

        # --- Table (Treeview) Area ---
        table_frame = tk.Frame(right_frame, bg="white", bd=1, relief=tk.GROOVE)
        table_frame.pack(fill=tk.BOTH, expand=1, padx=10, pady=(0, 15))

        scroll_x = tk.Scrollbar(table_frame, orient=tk.HORIZONTAL)
        scroll_y = tk.Scrollbar(table_frame, orient=tk.VERTICAL)

        self.student_table = ttk.Treeview(table_frame, columns=("id", "name", "email", "course"),
                                          xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)

        self.student_table.heading("id", text="Student ID")
        self.student_table.heading("name", text="Name")
        self.student_table.heading("email", text="Email")
        self.student_table.heading("course", text="Course")

        self.student_table['show'] = 'headings'
        self.student_table.column("id", width=70)
        self.student_table.column("name", width=160)
        self.student_table.column("email", width=160)
        self.student_table.column("course", width=130)

        self.student_table.pack(fill=tk.BOTH, expand=1)
        self.student_table.bind("<ButtonRelease-1>", self.get_cursor_data)


        self.fetch_data()

    # --- 3. Database & Logic Functions ---
    def add_student(self):
        if self.id_var.get() == "" or self.name_var.get() == "":
            messagebox.showerror("Error", "ID and Name are required!")
        else:
            try:
                self.cursor.execute("INSERT INTO students VALUES(?, ?, ?, ?)", (
                    self.id_var.get(),
                    self.name_var.get(),
                    self.email_var.get(),
                    self.course_var.get()
                ))
                self.conn.commit()
                self.fetch_data()
                self.clear_fields()
                messagebox.showinfo("Success", "Student added successfully!")
            except sqlite3.IntegrityError:
                messagebox.showerror("Error", "Student ID already exists!")

    def fetch_data(self):
        self.cursor.execute("SELECT * FROM students")
        rows = self.cursor.fetchall()
        self.student_table.delete(*self.student_table.get_children())
        for row in rows:
            self.student_table.insert('', tk.END, values=row)
        self.conn.commit()

    def clear_fields(self):
        self.id_var.set("")
        self.name_var.set("")
        self.email_var.set("")
        self.course_var.set("")
        self.search_txt.set("")

    def get_cursor_data(self, ev):
        cursor_row = self.student_table.focus()
        contents = self.student_table.item(cursor_row)
        row = contents['values']
        if row:
            self.id_var.set(row[0])
            self.name_var.set(row[1])
            self.email_var.set(row[2])
            self.course_var.set(row[3])

    def update_student(self):
        if self.id_var.get() == "":
            messagebox.showerror("Error", "Select a student to update!")
        else:
            self.cursor.execute("UPDATE students SET name=?, email=?, course=? WHERE id=?", (
                self.name_var.get(),
                self.email_var.get(),
                self.course_var.get(),
                self.id_var.get()
            ))
            self.conn.commit()
            self.fetch_data()
            self.clear_fields()
            messagebox.showinfo("Success", "Student record updated!")

    def delete_student(self):
        if self.id_var.get() == "":
            messagebox.showerror("Error", "Select a student to delete!")
        else:
            confirm = messagebox.askyesno("Confirm", "Are you sure you want to delete this record?")
            if confirm:
                self.cursor.execute("DELETE FROM students WHERE id=?", (self.id_var.get(),))
                self.conn.commit()
                self.fetch_data()
                self.clear_fields()
                messagebox.showinfo("Success", "Student record deleted!")

    def search_data(self):
        if self.search_txt.get() == "":
            messagebox.showerror("Error", "Please enter something to search!")
            return


        query = f"SELECT * FROM students WHERE {self.search_by.get()} LIKE ?"
        self.cursor.execute(query, ('%' + self.search_txt.get() + '%',))
        rows = self.cursor.fetchall()

        if len(rows) != 0:
            self.student_table.delete(*self.student_table.get_children())
            for row in rows:
                self.student_table.insert('', tk.END, values=row)
        else:
            messagebox.showinfo("No Results", "No students found matching the criteria.")


if __name__ == "__main__":
    root = tk.Tk()
    app = StudentApp(root)
    root.mainloop()