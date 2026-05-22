import tkinter as tk
from PIL import Image, ImageTk
import cv2

# Load cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# Start camera
cap = cv2.VideoCapture(0)

# Function to update frame
def update_frame():
    ret, frame = cap.read()

    if ret:
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)

        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)

        # Convert to RGB for Tkinter
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame_rgb)
        img = img.resize((500, 400))

        imgtk = ImageTk.PhotoImage(image=img)
        label.config(image=imgtk)
        label.image = imgtk

    label.after(10, update_frame)

# Stop camera
def stop_camera():
    cap.release()
    root.destroy()

# GUI window
root = tk.Tk()
root.title("Real-Time Face Detection")
root.geometry("520x480")

# Title
title = tk.Label(root, text="Face Detection Camera", font=("Arial", 16))
title.pack(pady=10)

# Video display
label = tk.Label(root)
label.pack()

# Stop button
btn = tk.Button(root, text="Stop Camera", command=stop_camera, font=("Arial", 12))
btn.pack(pady=10)

# Footer
footer = tk.Label(root, text="Developed by Siddharth", font=("Arial", 9))
footer.pack(side="bottom", anchor="e", padx=10, pady=10)

# Start updating frames
update_frame()

root.mainloop()
