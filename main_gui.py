from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import subprocess
from tkinter import messagebox
from database import get_connection
from tkinter import simpledialog



class Face_Recognition_Attendance_System:

    def register_face(self):
            
        student_id = simpledialog.askstring("Register Face", "Enter Student ID:")

        if student_id:
            subprocess.run(["python", "register_faces.py", student_id])
        else:
            messagebox.showwarning("Warning", "Student ID is required.")

    def train_model(self):
        subprocess.run(["python", "train_model.py"])
        messagebox.showinfo("Success", "Training completed successfully.")

    def mark_attendance(self):
        subprocess.run(["python", "mark_attendance.py"])

        try:
            with open("attendance_result.txt", "r", encoding="utf-8") as f:
                result = f.read().strip()

            if result:
                messagebox.showinfo("Attendance Result", result)
            else:
                messagebox.showwarning("Attendance Result", "No result found.")
        except FileNotFoundError:
            messagebox.showwarning("Attendance Result", "Result file not found.")

    def mark_absent(self):
        subprocess.run(["python", "mark_absent.py"])

        try:
            with open("absent_result.txt", "r", encoding="utf-8") as f:
                result = f.read().strip()

            if result:
                messagebox.showinfo("Absent Result", result)
            else:
                messagebox.showwarning("Absent Result", "No result found.")
        except FileNotFoundError:
            messagebox.showwarning("Absent Result", "Result file not found.")

    def show_attendance(self):
        
        attendance_window = Toplevel(self.root)
        attendance_window.title("Attendance Records")
        attendance_window.geometry("900x500")

        title = Label(attendance_window, text="Attendance Records",font=("Cambria", 20, "bold"), bg="black", fg="aqua")
        title.pack(fill=X)

        # Table Frame
        table_frame = Frame(attendance_window, bd=2, relief=RIDGE)
        table_frame.place(x=10, y=50, width=880, height=430)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        self.attendance_table = ttk.Treeview(
            table_frame,
            columns=("student_id", "name", "date", "time", "status"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=self.attendance_table.xview)
        scroll_y.config(command=self.attendance_table.yview)

        self.attendance_table.heading("student_id", text="Student ID")
        self.attendance_table.heading("name", text="Name")
        self.attendance_table.heading("date", text="Date")
        self.attendance_table.heading("time", text="Time")
        self.attendance_table.heading("status", text="Status")

        self.attendance_table["show"] = "headings"

        self.attendance_table.column("student_id", width=100)
        self.attendance_table.column("name", width=200)
        self.attendance_table.column("date", width=100)
        self.attendance_table.column("time", width=100)
        self.attendance_table.column("status", width=100)

        self.attendance_table.pack(fill=BOTH, expand=1)

        # Fetch data from database
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT student_id, name, date, time, status FROM attendance ORDER BY id DESC")
        rows = cursor.fetchall()

        for row in rows:
            self.attendance_table.insert("", END, values=row)

        cursor.close()
        conn.close()



    def manage_students(self):
        student_window = Toplevel(self.root)
        student_window.title("Manage Students")
        student_window.geometry("700x500")

        title = Label(student_window, text="Manage Students",font=("Cambria", 20, "bold"), bg="black", fg="aqua")
        title.pack(fill=X)

        # Input Frame
        input_frame = Frame(student_window, bd=2, relief=RIDGE)
        input_frame.place(x=10, y=50, width=680, height=100)

        Label(input_frame, text="Std Roll No. :", font=("Cambria", 12, "bold")).grid(row=0, column=0, padx=10, pady=10)
        student_id_entry = Entry(input_frame, font=("Cambria", 12))
        student_id_entry.grid(row=0, column=1, padx=10, pady=10)

        Label(input_frame, text="Student Name :", font=("Cambria", 12, "bold")).grid(row=0, column=2, padx=10, pady=10)
        student_name_entry = Entry(input_frame, font=("Cambria", 12), width=20)
        student_name_entry.grid(row=0, column=3, padx=10, pady=10)

        # Table Frame
        table_frame = Frame(student_window, bd=2, relief=RIDGE)
        table_frame.place(x=10, y=160, width=680, height=300)

        scroll_x = ttk.Scrollbar(table_frame, orient=HORIZONTAL)
        scroll_y = ttk.Scrollbar(table_frame, orient=VERTICAL)

        student_table = ttk.Treeview(
            table_frame,
            columns=("std roll no.", "std name"),
            xscrollcommand=scroll_x.set,
            yscrollcommand=scroll_y.set
        )

        scroll_x.pack(side=BOTTOM, fill=X)
        scroll_y.pack(side=RIGHT, fill=Y)

        scroll_x.config(command=student_table.xview)
        scroll_y.config(command=student_table.yview)

        student_table.heading("std roll no.", text="Std Roll No.")
        student_table.heading("std name", text="Std Name")

        student_table["show"] = "headings"

        student_table.column("std roll no.", width=100)
        student_table.column("std name", width=300)

        student_table.pack(fill=BOTH, expand=1)

        # Functions inside manage_students
        def fetch_students():
            student_table.delete(*student_table.get_children())
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM students ORDER BY student_id ASC")
            rows = cursor.fetchall()
            for row in rows:
                student_table.insert("", END, values=row)
            cursor.close()
            conn.close()

        def add_student():
            sid = student_id_entry.get()
            name = student_name_entry.get()

            if sid == "" or name == "":
                messagebox.showwarning("Warning", "All fields are required.")
                return

            try:
                conn = get_connection()
                cursor = conn.cursor()
                cursor.execute("INSERT INTO students (student_id, name) VALUES (%s, %s)", (sid, name))
                conn.commit()
                cursor.close()
                conn.close()

                messagebox.showinfo("Success", "Student added successfully.")
                student_id_entry.delete(0, END)
                student_name_entry.delete(0, END)
                fetch_students()
            except Exception as e:
                messagebox.showerror("Error", f"Error: {e}")

        def delete_student():
            sid = student_id_entry.get()

            if sid == "":
                messagebox.showwarning("Warning", "Enter Student ID to delete.")
                return

            try:
                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute("DELETE FROM attendance WHERE student_id = %s", (sid,))
                cursor.execute("DELETE FROM students WHERE student_id = %s", (sid,))
                conn.commit()

                cursor.close()
                conn.close()

                messagebox.showinfo("Success", f"Student ID {sid} deleted successfully.")
                student_id_entry.delete(0, END)
                student_name_entry.delete(0, END)
                fetch_students()
            except Exception as e:
                messagebox.showerror("Error", f"Error: {e}")

        # Buttons
        btn_add = Button(input_frame, text="Add Student", font=("Cambria", 12, "bold"),bg="green", fg="white", command=add_student)
        btn_add.grid(row=1, column=1, padx=10, pady=10)

        btn_delete = Button(input_frame, text="Delete Student", font=("Cambria", 12, "bold"),bg="red", fg="white", command=delete_student)
        btn_delete.grid(row=1, column=2, padx=10, pady=10)

        btn_refresh = Button(input_frame, text="Refresh", font=("Cambria", 12, "bold"),bg="blue", fg="white", command=fetch_students)
        btn_refresh.grid(row=1, column=3, padx=10, pady=10)

        fetch_students()

    
    def __init__(self,root):
        self.root = root
        self.root.geometry("1250x660+3+3")
        self.root.title("Face Recognition Attendance System")


        #Background image
        img = Image.open(r"Project_images\face_image_1.jpg")
        img = img.resize((1250,660))
        self.photoimg = ImageTk.PhotoImage(img)

        photo = Label(self.root, image=self.photoimg)
        photo.place(x=0,y=0,width=1250,height=660)

        #Project Title
        title = Label(text = "FACE  RECOGNITON  ATTENDANCE  SYSTEM", font = ("Cambria",35,"bold"), bg = "black", fg = "aqua")
        title.place(x=0,y=0,width=1270,height=50)

        # Button for Manage Students
        img1 = Image.open(r"D:\face_attendance_mini\Project_images\Students_Detail_image2.webp")
        img1 = img1.resize((200, 200))
        self.photoimg1 = ImageTk.PhotoImage(img1)

        b1 = Button(self.root, image=self.photoimg1, cursor="hand2", command=self.manage_students)
        b1.place(x=150, y=100, width=200, height=200)

        b1_1 = Button(self.root, text="Manage Students", cursor="hand2",font=("Cambria", 15, "bold"), bg="black", fg="aqua", command=self.manage_students)
        b1_1.place(x=150, y=290, width=200, height=25)

        #Button for Register Faces
        img2 = Image.open(r"D:\face_attendance_mini\Project_images\Students_Photos_image.avif")
        img2 = img2.resize((200,200))
        self.photoimg2 = ImageTk.PhotoImage(img2)

        b2 = Button(image = self.photoimg2,cursor="hand2",command=self.register_face)
        b2.place(x=450,y=100,width=200,height=200)

        b2_1 = Button(root,text="Register Face",cursor="hand2",font = ("Cambria",15,"bold"), bg = "black", fg = "aqua",command=self.register_face)
        b2_1.place(x=450,y=290,width=200,height=25)

        #Button for Train Model
        img3 = Image.open(r"D:\face_attendance_mini\Project_images\Train_data_image.avif")
        img3 = img3.resize((200,200))
        self.photoimg3 = ImageTk.PhotoImage(img3)

        b3 = Button(image = self.photoimg3,cursor="hand2",command=self.train_model)
        b3.place(x=750,y=100,width=200,height=200)

        b3_1 = Button(root,text="Train Data",cursor="hand2",font = ("Cambria",15,"bold"), bg = "black", fg = "aqua",command=self.train_model)
        b3_1.place(x=750,y=290,width=200,height=25)


        #Button for Mark Attendance
        img4 = Image.open(r"D:\face_attendance_mini\Project_images\face_image_2.avif")
        img4 = img4.resize((200,200))
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b4 = Button(image = self.photoimg4,cursor="hand2",command=self.mark_attendance)
        b4.place(x=150,y=400,width=200,height=200)

        b4_1 = Button(root,text="Mark Attendance",cursor="hand2",font = ("Cambria",15,"bold"), bg = "black", fg = "aqua",command=self.mark_attendance)
        b4_1.place(x=150,y=590,width=200,height=25)


        #Button for Mark Absent
        img5 = Image.open(r"D:\face_attendance_mini\Project_images\absent_image.jpg")
        img5 = img5.resize((200,200))
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b5 = Button(image = self.photoimg5,cursor="hand2",command=self.mark_absent)
        b5.place(x=450,y=400,width=200,height=200)

        b5_1 = Button(root,text="Mark Absent",cursor="hand2",font = ("Cambria",15,"bold"), bg = "black", fg = "aqua",command=self.mark_absent)
        b5_1.place(x=450,y=590,width=200,height=25)


        #Button for Show Attendance
        img6 = Image.open(r"D:\face_attendance_mini\Project_images\Attendance_image.jpeg")
        img6 = img6.resize((200,200))
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b6 = Button(image = self.photoimg6,cursor="hand2",command=self.show_attendance)
        b6.place(x=750,y=400,width=200,height=200)

        b6_1 = Button(root,text="Show Attendance",cursor="hand2",font = ("Cambria",15,"bold"), bg = "black", fg = "aqua",command=self.show_attendance)
        b6_1.place(x=750,y=590,width=200,height=25)






if __name__ == "__main__":
    root = Tk()
    object = Face_Recognition_Attendance_System(root)
    root.mainloop()
    