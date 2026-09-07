from tkinter import *

def miles_to_km(miles_input, km_amount_label):
    try:
        km = float(miles_input.get()) * 1.60934
        km_amount_label.config(text=f"{km:.2f}")
    except ValueError:
        km_amount_label.config(text="Invalid input")

def main():
    window = Tk()
    window.title("Miles to KM Converter")
    window.minsize(width=500, height=300)

    # Inputs
    miles_input = Entry(width=10)
    print(miles_input.get())
    miles_input.grid(column=1, row=0)

    # Labels
    miles_label = Label(window, text="Miles", font=("Arial", 24, "bold"))
    miles_label.grid(column=2, row=0)

    is_equal_to_label = Label(window, text="is equal to", font=("Arial", 24, "bold"))
    is_equal_to_label.grid(column=0, row=1)

    km_amount_label = Label(window, text="0", font=("Arial", 24, "bold"))
    km_amount_label.grid(column=1, row=1)

    km_label = Label(window, text="KM", font=("Arial", 24, "bold"))
    km_label.grid(column=2, row=1)

    # Buttons
    calculate_button = Button(window, text="Click Me", command=lambda: miles_to_km(miles_input, km_amount_label))
    calculate_button.grid(column=1, row=2)

    window.mainloop()

if __name__ == "__main__":
    main()