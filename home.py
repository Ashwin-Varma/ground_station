import tkinter as tk
import subprocess
import os
import sys
import csv

python_executable = sys.executable

#Creation OF the Windows
root = tk.Tk()
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
root.title("Ground_Station")
root.configure(bg='#000000')
root.geometry(f"{screen_width}x{screen_height}")


#change of button colours
def on_enter(event):
    event.widget['background'] = 'white'

def on_leave(event):
    event.widget['background'] = '#00008B'

#for after the launch analysis
def open_reconstruct():
    entry_frame = tk.Frame(root, bg='#000F4E')
    entry_frame.place(x=400, y=400)

    entry = tk.Entry(entry_frame, font=("Arial", 16), width=30)
    entry.pack()

    error_label = tk.Label(entry_frame, text="", fg="white", bg="#000F4E", font=("Arial", 12))
    error_label.pack()

    def check_file(event=None):
        filename = entry.get()
        if os.path.isfile(filename):
            selected_filename = filename
            print(f"✅ File exists: {filename}")
            entry_frame.destroy()
            root.unbind("<Button-1>")
            subprocess.Popen([python_executable, 'reconstruct.py',filename])

        else:
            error_label.config(text="❌ File does not exist")

    # Bind Enter key to check_file
    entry.bind("<Return>", check_file)

    def remove_if_outside(event):
        x, y = event.x_root, event.y_root

        # Get entry_frame's position and size
        fx = entry_frame.winfo_rootx()
        fy = entry_frame.winfo_rooty()
        fw = entry_frame.winfo_width()
        fh = entry_frame.winfo_height()

        # Check if click is outside the frame
        if not (fx <= x <= fx + fw and fy <= y <= fy + fh):
            entry_frame.destroy()
            root.unbind("<Button-1>")

    # Bind mouse clicks anywhere on the root window
    root.bind("<Button-1>", remove_if_outside)


#The main Running frame
def open_launch():
    #opening the text file to type file name
    entry_frame = tk.Frame(root, bg='#000000')
    entry_frame.place(x=850, y=300)

    file_label = tk.Label( text="enter file name", font=("Segoe UI", 26, "bold"), fg="orange", bg="#000000")
    file_label.place(x=850,y=250)

    entry = tk.Entry(entry_frame, font=("Arial", 16), width=30)
    entry.pack()

    error_label = tk.Label(entry_frame, text="", fg="white", bg="#000000", font=("Arial", 12))
    error_label.pack()

    #opening new window
    def open_file(event=None):
        filename = entry.get()
        payload="payload_"+filename
        flight="flight_"+filename

        #subprocess.Popen([python_executable, 'fake_flight.py',FCC_file])
        #subprocess.Popen([python_executable, 'payload_serial.py', payload_file])
        subprocess.Popen([python_executable, 'GUI.py',payload,flight,filename])
        entry_frame.destroy()
        file_label.destroy()

        root.unbind("<Button-1>")


    # Bind Enter key to check_file
    entry.bind("<Return>", open_file)

    def remove_if_outside(event):
        x, y = event.x_root, event.y_root

        # Get entry_frame's position and size
        fx = entry_frame.winfo_rootx()
        fy = entry_frame.winfo_rooty()
        fw = entry_frame.winfo_width()
        fh = entry_frame.winfo_height()

        # Check if click is outside the frame
        if not (fx <= x <= fx + fw and fy <= y <= fy + fh):
            entry_frame.destroy()
            file_label.destroy()
            root.unbind("<Button-1>")

    # Bind mouse clicks anywhere on the root window
    root.bind("<Button-1>", remove_if_outside)


#buttons

raset_logo = tk.PhotoImage(file="raset_logo.png")
logo_label = tk.Label( image=raset_logo, bg="black")
logo_label.image = raset_logo
logo_label.place(x=2, y=2)

launch_button = tk.Button(root, text="LAUNCH", width=6, height=3,bg="#00008B",font=("Segoe UI", 26, "bold"),fg="orange", command=lambda: open_launch())
reconstruct_button = tk.Button(root, text="RECONSTRUCT",bg="#00008B", width=6, height=3,font=("Segoe UI", 26, "bold"),fg="orange", command=lambda: open_reconstruct())


launch_button.place(x=400, y=75, width=400, height=200)
reconstruct_button.place(x=400, y=375, width=400, height=200)


launch_button.bind("<Enter>", on_enter)
launch_button.bind("<Leave>", on_leave)


reconstruct_button.bind("<Enter>", on_enter)
reconstruct_button.bind("<Leave>", on_leave)



# Start the main loop
root.mainloop()