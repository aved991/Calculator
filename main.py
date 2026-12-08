import customtkinter as ctk

ctk.set_appearance_mode("Light")

app=ctk.CTk()
app.title("Calculator")
app.geometry("400x600")

main_frame = ctk.CTkFrame(app)
main_frame.pack(fill="both", expand= True, padx=20, pady=20)

display_frame = ctk.CTkFrame(
    main_frame,
    fg_color="#FFFFFF",
    corner_radius= 15,
    height=150)
display_frame.pack(fill="x", padx=10, pady=10)

expression_label = ctk.CTkLabel(
    display_frame,
    text="",
    text_color="#888888",
    font=("Arial",18),
    anchor="e"
)
expression_label.pack(fill="x", padx=15, pady=10)

result_label = ctk.CTkLabel(
    display_frame,
    text="0",
    font=("Arial",32),
    text_color="black",
    anchor="e"
)
result_label.pack(fill="x", padx=15, pady=10)

keypad_frame= ctk.CTkFrame(main_frame)
keypad_frame.pack(fill="both", expand=True, padx=10, pady=10)

buttons=[
    ["AC","DEL","%","÷"],
    ["7",'8','9','x'],
    ['4','5','6','-'],
    ["1", "2", "3", "+"],
    ["±","0",".","="]
    ]

current_input = ""
first_operand= None
selected_operator= None
waiting_for_second_operand= False
just_calculated = False

def handle_button_click(value):
    global current_input
    global first_operand, selected_operator
    global waiting_for_second_operand, just_calculated

    # Clear everything
    if value == "AC":
        current_input = ""
        first_operand=None
        selected_operator=None
        waiting_for_second_operand=False
        just_calculated=False

        expression_label.configure(text="")
        result_label.configure(text="0")
        return
    
    # Delete last digit
    elif value == "DEL":
        if not waiting_for_second_operand:
            current_input = current_input[:-1]

            expression_label.configure(text=current_input)
            result_label.configure(text=current_input or "0")
        return

    # Number input
    elif value.isdigit():
        if waiting_for_second_operand or just_calculated:
            current_input = ""
            waiting_for_second_operand = False
            just_calculated = False

        current_input +=value

        if first_operand is not None and selected_operator is not None:
            expression_label.configure(
                text = f"{first_operand:g} {selected_operator} {current_input}"
            )
        else:
            expression_label.configure(text = current_input)

        result_label.configure(text = current_input)

        return

    # Decimal input
    elif value == ".":
        if waiting_for_second_operand or just_calculated:
            current_input=""
            waiting_for_second_operand=False
            just_calculated=False

        if "." not in current_input:
            current_input = (current_input or "0") + "."

        expression_label.configure(text=current_input)
        result_label.configure(text=current_input)
        return

    # Arithmetic operators
    elif value in ["+","-","x","÷"]:
        if current_input:
            first_operand= float(current_input)
            selected_operator= value
            waiting_for_second_operand = True
            just_calculated = False

            expression_label.configure(text=f"{current_input}{value}")
        return
    
    # Calculate result
    elif value == "=":
        if first_operand is None or selected_operator is None:
            return

        if not current_input or waiting_for_second_operand:
            return

        # Declare and assign second operand
        second_operand = float(current_input)

        # Perform calculation
        if selected_operator == "+":
            result = first_operand + second_operand

        elif selected_operator == "-":
            result = first_operand - second_operand

        elif selected_operator == "x":
            result = first_operand * second_operand

        elif selected_operator == "÷":
            if second_operand == 0:
                expression_label.configure(text="Division by zero")
                result_label.configure(text="Error")

                current_input = ""
                first_operand = None
                selected_operator = None
                waiting_for_second_operand = False
                just_calculated = True
                return

            result = first_operand / second_operand

        # Format result
        if result.is_integer():
            result = int(result)

        # Format operands for display

        first_display = int(first_operand) if first_operand.is_integer() else first_operand
        second_display = int(second_operand) if second_operand.is_integer() else second_operand

        # Update display
        expression_label.configure(
            text=f"{first_display} {selected_operator} {second_display} ="
        )

        result_label.configure(text=str(result))

        # Reset calculation state
        current_input = str(result)
        first_operand = None
        selected_operator = None
        waiting_for_second_operand = False
        just_calculated = True


    # Percentage
    elif value == "%":
        if current_input and not waiting_for_second_operand:
            current_input = str(float(current_input) / 100)

            if float(current_input).is_integer():
                current_input = str(int(float(current_input)))

            expression_label.configure(text=current_input)
            result_label.configure(text=current_input)
        return

    # Positive / Negative toggle
    elif value == "±":
        if current_input and not waiting_for_second_operand:
            if current_input.startswith("-"):
                current_input = current_input[1:]
            else:
                current_input = "-" + current_input

            expression_label.configure(text=current_input)
            result_label.configure(text=current_input)
        return


for row_index, row_values in enumerate(buttons):
    for col_index, button_text in enumerate(row_values):

        if button_text in ["÷", "x", "-", "+"]:
            fg_color="#E6BD91"
            text_color="#000000"

        elif button_text in ["AC", "DEL", "%", "±"]:
            fg_color = "#E5E7EB"
            text_color = "#070707"

        else:
            fg_color = "#F2F4F9"
            text_color="#222222"

        button = ctk.CTkButton(
            keypad_frame,
            text= button_text,
            font=("Arial", 20),
            width=65,
            height=65,
            fg_color= fg_color ,
            text_color=text_color ,
            corner_radius=15,
            hover_color="#D1D5DB",
            command=lambda value = button_text: handle_button_click(value)
        )

        button.grid(
            row=row_index,
            column=col_index,
            padx=5,
            pady=5,
            sticky="nsew"
        )

for i in range(5):
    keypad_frame.grid_rowconfigure(i, weight=1)

for i in range(4):
    keypad_frame.grid_columnconfigure(i, weight=1)

# Run application
app.mainloop()
