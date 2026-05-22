import cv2
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

# Load face cascade
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Function to open file and detect face
def open_image():
    file_path = filedialog.askopenfilename()
    
    if not file_path:
        return
    
    img = cv2.imread(file_path)

    if img is None:
        print("Error: Image not found")
        return

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)

    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 3)

    # Convert OpenCV image (BGR) to RGB
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Convert to PIL image
    img_pil = Image.fromarray(img_rgb)

    # Resize for GUI
    img_pil = img_pil.resize((400, 400))

    img_tk = ImageTk.PhotoImage(img_pil)

    panel.config(image=img_tk)
    panel.image = img_tk


# GUI window
root = tk.Tk()
root.title("Face Detection App")
root.geometry("500x500")

# Button
btn = tk.Button(root, text="Select Image", command=open_image, font=("Arial", 14))
btn.pack(pady=20)

# Image display
panel = tk.Label(root)
panel.pack()

# Footer text
footer = tk.Label(root, text="Developed by Siddharth", font=("Arial", 10))
footer.pack(side="bottom", anchor="e", padx=10, pady=10)

root.mainloop()
 
