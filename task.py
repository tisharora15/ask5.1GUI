import RPi.GPIO as GPIO
import tkinter as tk

GPIO.setmode(GPIO.BOARD)

red_pin = 15
green_pin = 13
yellow_pin = 11

GPIO.setup(red_pin, GPIO.OUT)
GPIO.setup(green_pin, GPIO.OUT)
GPIO.setup(yellow_pin, GPIO.OUT)

GPIO.output(red_pin, GPIO.LOW)
GPIO.output(green_pin, GPIO.LOW)
GPIO.output(yellow_pin, GPIO.LOW)


def turn_on_led():
    choice = led_choice.get()
    
    if choice == "Red":
        GPIO.output(red_pin, GPIO.HIGH)
        GPIO.output(green_pin, GPIO.LOW)
        GPIO.output(yellow_pin, GPIO.LOW)

    elif choice == "Green":
        GPIO.output(red_pin, GPIO.LOW)
        GPIO.output(green_pin, GPIO.HIGH)
        GPIO.output(yellow_pin, GPIO.LOW)

    elif choice == "Yellow":
        GPIO.output(red_pin, GPIO.LOW)
        GPIO.output(green_pin, GPIO.LOW)
        GPIO.output(yellow_pin, GPIO.HIGH)

def close():
    GPIO.cleanup()
    root.destroy()

root = tk.Tk()
root.title("RPi LED Controller")
root.geometry("300x200")


led_choice = tk.StringVar()
led_choice.set("Red")


tk.Radiobutton(root, text="Red LED", variable=led_choice, value="Red", command=turn_on_led).pack(anchor="w")
tk.Radiobutton(root, text="Green LED", variable=led_choice, value="Green", command=turn_on_led).pack(anchor="w")
tk.Radiobutton(root, text="Yellow LED", variable=led_choice, value="Yellow", command=turn_on_led).pack(anchor="w")

tk.Button(root, text="Exit", command=close).pack(pady=20)


root.mainloop()
