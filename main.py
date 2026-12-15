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
expression=[]

def format_result(number):
    if number.is_integer():
        return str(int(number))
    return str(number)

def handle_button_click(value):
    global current_input
    global first_operand, selected_operator
    global waiting_for_second_operand, just_calculated
    global expression

    # Clear everything
    if value == "AC":
        current_input = ""
        first_operand=None
        selected_operator=None
        waiting_for_second_operand=False
        just_calculated=False

        expression.clear()

        expression_label.configure(text="")
        result_label.configure(text="0")
        return
    
    # Delete last digit
    elif value == "DEL":

        # Case 1: Remove an operator before entering the second operand
        if waiting_for_second_operand:
            if expression and expression[-1] in ["+", "-", "x", "÷"]:
                expression.pop()

            waiting_for_second_operand = False
            first_operand = None
            selected_operator = None

        # Case 2: Delete the current number
        elif current_input:
            current_input = current_input[:-1]

            if current_input:
                if expression and isinstance(expression[-1], (int, float)):
                    expression[-1] = float(current_input)
            else:
                if len(expression) > 1:
                    expression.pop()
                else:
                    expression.clear()

        # Case 3: Remove an operator after deleting the second operand
        elif expression and expression[-1] in ["+", "-", "x", "÷"]:
            expression.pop()

            if expression:
                current_input = format_result(float(expression[-1]))
                first_operand = float(current_input)
            else:
                current_input = ""

            selected_operator = None
            waiting_for_second_operand = False

        expression_label.configure(
            text="".join(str(item) for item in expression) or "0"
        )
        result_label.configure(text=current_input or "0")
        return

    # Number input
    elif value.isdigit():
        if just_calculated:
            current_input = ""
            expression.clear()
            just_calculated = False

        elif waiting_for_second_operand:
            current_input= ""
            waiting_for_second_operand = False

        current_input +=value

        if expression and isinstance(expression[-1], (int,float)):
            expression[-1]= float(current_input)
        else:
            expression.append(float(current_input))

        if first_operand is not None and selected_operator is not None:
            expression_label.configure(
                text="".join(str(item) for item in expression)
                )
        else:
            expression_label.configure(text=current_input)

        result_label.configure(text=current_input)
        return

    # Decimal input
    elif value == ".":
        if just_calculated:
            current_input=""
            expression.clear()
            just_calculated=False

        elif waiting_for_second_operand:
            current_input=""
            waiting_for_second_operand = False

        if "." not in current_input:
            current_input = (current_input or "0") + "."

            if expression and isinstance(expression[-1],(int,float)):
                expression[-1] = float(current_input)
            else:
                expression.append(float(current_input))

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

            if expression and expression[-1] in ["+", "-", "x", "÷"]:
                expression[-1] = value
            else:
                expression.append(value)

                expression_label.configure(
                    text="".join(str(item) for item in expression)
                )
        return
    
    # Calculate result
    elif value == "=":

        # Validate expression
        if len(expression) < 3 or len(expression) % 2 == 0:
            return

        # Initialize result
        result = expression[0]

        # Sequential Calculation loop
        for i in range(1, len(expression), 2):
            operator = expression[i]
            next_number = expression[i+1]

            if operator == "+":
                result = result + next_number
    
            elif operator == "-":
                result = result - next_number
    
            elif operator == "x":
                result = result * next_number
    
            elif operator == "÷":

                if next_number == 0:
                    result_label.configure(text="Undefined")
                    expression_label.configure(text="Cannot divide by zero")
                    
                    expression.clear()
                    current_input = ""
                    first_operand = None
                    selected_operator = None
                    waiting_for_second_operand = False
                    just_calculated = True

                    return
                result = result / next_number

        expression_label.configure(
            text="".join(str(item) for item in expression)
            )
        result_label.configure(text=format_result(result))
        expression.clear()
        expression.append(float(result))

        # Reset calculation state
        current_input = format_result(result)
        waiting_for_second_operand = False
        just_calculated = True

    # Percentage
    elif value == "%":
        if current_input and not waiting_for_second_operand:
            current_input = str(float(current_input) / 100)

            if float(current_input).is_integer():
                current_input = str(int(float(current_input)))

            if expression and isinstance(expression[-1], (int, float)):
                expression[-1]= float(current_input)

            if len(expression) > 1:
                expression_label.configure(
                    text="".join(str(item) for item in expression)
                )
                
            else:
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
        
                if expression and isinstance(expression[-1], (int, float)):
                    expression[-1] = float(current_input)
        
                if len(expression) > 1:
                    expression_label.configure(
                        text="".join(str(item) for item in expression)
                    )
                else:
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
