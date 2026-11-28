import customtkinter as ctk

ctk.set_appearance_mode("Light")

app=ctk.CTk()
app.title("Calculator")
app.geometry("400x600")

main_frame = ctk.CTkFrame(app)
main_frame.pack(fill="both", expand= True, padx=20, pady=20)

display_frame = ctk.CTkFrame(main_frame, fg_color="white", height=150)
display_frame.pack(fill="x", padx=10, pady=10)

expression_label = ctk.CTkLabel(
    display_frame,
    text="125+75",
    font=("Arial",18),
    anchor="e"
)

expression_label.pack(fill="x", padx=15, pady=10)

# Run application
app.mainloop()

