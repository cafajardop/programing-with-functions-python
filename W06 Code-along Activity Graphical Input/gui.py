import tkinter as tk
from tkinter import Frame, Label, Button
from number_entry import IntEntry

def main():
    # Create the Tk root object.
    root = tk.Tk()

    # Create the main window (frame).
    frm_main = Frame(root)
    frm_main.master.title("Monthly Savings")
    frm_main.pack(padx=4, pady=3, fill=tk.BOTH, expand=1)

    # Populate the main window with widgets.
    populate_main_window(frm_main)

    # Start the tkinter event loop.
    root.mainloop()


def populate_main_window(frm_main):
    """Populate the main window with labels, entry boxes, and buttons.

    Parameter
        frm_main: the main frame (window)
    Return: nothing
    """
    # Input labels and entries
    lbl_income = Label(frm_main, text="Monthly income ($):")
    ent_income = IntEntry(frm_main, width=8, lower_bound=0, upper_bound=1_000_000)

    lbl_expenses = Label(frm_main, text="Monthly expenses ($):")
    ent_expenses = IntEntry(frm_main, width=8, lower_bound=0, upper_bound=1_000_000)

    # Output labels
    lbl_result_title = Label(frm_main, text="Result:")
    lbl_result = Label(frm_main, width=26)  # will show the savings message

    # Clear button
    btn_clear = Button(frm_main, text="Clear")

    # Layout (grid)
    lbl_income.grid(       row=0, column=0, padx=3, pady=3, sticky="e")
    ent_income.grid(       row=0, column=1, padx=3, pady=3)
    lbl_expenses.grid(     row=1, column=0, padx=3, pady=3, sticky="e")
    ent_expenses.grid(     row=1, column=1, padx=3, pady=3)

    lbl_result_title.grid( row=2, column=0, padx=(30,3), pady=3, sticky="e")
    lbl_result.grid(       row=2, column=1, padx=3, pady=3, sticky="w")

    btn_clear.grid(        row=3, column=0, padx=3, pady=3, columnspan=2, sticky="w")

    # --- Behavior functions ---

    def calculate(event):
        """Compute and display monthly savings based on income and expenses."""
        try:
            income = ent_income.get()
            expenses = ent_expenses.get()

            savings = income - expenses

            if savings > 0:
                lbl_result.config(text=f"You saved ${savings:,d} this month.", fg="green")
            elif savings == 0:
                lbl_result.config(text="You broke even this month.", fg="orange")
            else:
                lbl_result.config(text=f"You overspent by ${abs(savings):,d}.", fg="red")

        except ValueError:
            # If any entry is empty or invalid while typing, clear the output.
            lbl_result.config(text="", fg="black")

    def clear():
        """Clear all the inputs and outputs."""
        btn_clear.focus()
        ent_income.clear()
        ent_expenses.clear()
        lbl_result.config(text="", fg="black")
        ent_income.focus()

    # Bind calculate to both entries on each key release.
    ent_income.bind("<KeyRelease>", calculate)
    ent_expenses.bind("<KeyRelease>", calculate)

    # Bind the clear function to the Clear button.
    btn_clear.config(command=clear)

    # Give keyboard focus to the first entry.
    ent_income.focus()


if __name__ == "__main__":
    main()
