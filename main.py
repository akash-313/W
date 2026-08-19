import time
import tkinter as tk

# Step 1: Get inputs from the user in the console
name = input("Enter your name: ")
age = input("Enter your age: ")

print(f"\nHi {name}, Congratulations!\n")
time.sleep(1)
print("YOUR PHONE IS HACKED...")
time.sleep(2)

# Step 2: Create a full-screen animated display using Tkinter
root = tk.Tk()
root.attributes("-fullscreen", True)  # Make window full screen
root.configure(bg="black")  # Set background color to black

# Configure label for the animated text
label = tk.Label(
    root,
    text="HACKED",
    font=("Helvetica", 60, "bold"),
    fg="red",
    bg="black",
)
label.pack(expand=True)


# Function to handle blinking animation and dynamic text scaling
def animate(count=0):
    colors = ["red", "darkred", "black", "crimson"]
    current_color = colors[count % len(colors)]
    label.config(fg=current_color)

    # Alternate text to enhance effect
    if count % 2 == 0:
        label.config(text=f"SYSTEM HACKED\n\nUSER: {name.upper()}")
    else:
        label.config(text="YOUR PHONE IS HACKED!")

    # Repeat every 400 milliseconds
    root.after(400, animate, count + 1)


# Allow exiting the full screen with the Escape key
root.bind("<Escape>", lambda event: root.destroy())

# Start animation and GUI loop
animate()
root.mainloop()
