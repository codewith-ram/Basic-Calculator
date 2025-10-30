import customtkinter as ctk
import math
import re
from tkinter import font

class ModernCalculator(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configure window
        self.title("Modern Calculator")
        self.geometry("350x600")
        self.minsize(350, 600)
        
        # Set theme and appearance
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Fonts
        self.display_font = ctk.CTkFont(family="Segoe UI", size=36, weight="bold")
        self.button_font = ctk.CTkFont(family="Segoe UI", size=20, weight="bold")
        self.small_button_font = ctk.CTkFont(family="Segoe UI", size=16)
        
        # Variables
        self.expression = ""
        self.history = []
        self.memory = 0
        
        self.create_widgets()
        
    def create_widgets(self):
        # Configure grid
        self.grid_columnconfigure((0, 1, 2, 3), weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Display frame
        self.display_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.display_frame.grid(row=0, column=0, columnspan=4, padx=20, pady=(20, 10), sticky="nsew")
        
        # Display
        self.display_var = ctk.StringVar(value="0")
        self.display = ctk.CTkLabel(
            self.display_frame,
            textvariable=self.display_var,
            font=self.display_font,
            anchor="e",
            justify="right"
        )
        self.display.pack(fill="both", expand=True)
        
        # History label
        self.history_var = ctk.StringVar()
        self.history_label = ctk.CTkLabel(
            self.display_frame,
            textvariable=self.history_var,
            font=("Segoe UI", 12),
            text_color="gray",
            anchor="e",
            justify="right"
        )
        self.history_label.pack(fill="x", pady=(0, 5))
        
        # Buttons
        buttons = [
            ("C", 1, 0, self.clear_all, "#FF3B30"),
            ("±", 1, 1, self.toggle_sign, "#A5A5A5"),
            ("%", 1, 2, self.percent, "#A5A5A5"),
            ("÷", 1, 3, lambda: self.append_operator("/"), "#FF9500"),
            
            ("7", 2, 0, lambda: self.append_number("7"), "#333333"),
            ("8", 2, 1, lambda: self.append_number("8"), "#333333"),
            ("9", 2, 2, lambda: self.append_number("9"), "#333333"),
            ("×", 2, 3, lambda: self.append_operator("*"), "#FF9500"),
            
            ("4", 3, 0, lambda: self.append_number("4"), "#333333"),
            ("5", 3, 1, lambda: self.append_number("5"), "#333333"),
            ("6", 3, 2, lambda: self.append_number("6"), "#333333"),
            ("-", 3, 3, lambda: self.append_operator("-"), "#FF9500"),
            
            ("1", 4, 0, lambda: self.append_number("1"), "#333333"),
            ("2", 4, 1, lambda: self.append_number("2"), "#333333"),
            ("3", 4, 2, lambda: self.append_number("3"), "#333333"),
            ("+", 4, 3, lambda: self.append_operator("+"), "#FF9500"),
            
            ("0", 5, 0, lambda: self.append_number("0"), "#333333", 2),
            (".", 5, 2, self.add_decimal, "#333333"),
            ("=", 5, 3, self.calculate, "#FF9500"),
        ]
        
        # Create buttons
        for button in buttons:
            text, row, col, command, color = button[:5]
            col_span = button[5] if len(button) > 5 else 1
            
            btn = ctk.CTkButton(
                self,
                text=text,
                command=command,
                fg_color=color,
                hover_color=self.adjust_brightness(color, 1.2),
                font=self.button_font if text != "0" else self.small_button_font,
                corner_radius=25,
                height=70
            )
            
            if text == "0":
                btn.grid(row=row, column=col, columnspan=col_span, padx=5, pady=5, sticky="nsew")
            else:
                btn.grid(row=row, column=col, columnspan=col_span, padx=5, pady=5, sticky="nsew")
        
        # Configure grid weights for rows and columns
        for i in range(1, 6):
            self.grid_rowconfigure(i, weight=1)
        for i in range(4):
            self.grid_columnconfigure(i, weight=1)
    
    def adjust_brightness(self, hex_color, factor):
        """Adjust color brightness"""
        hex_color = hex_color.lstrip('#')
        r, g, b = int(hex_color[0:2], 16), int(hex_color[2:4], 16), int(hex_color[4:6], 16)
        r = min(255, int(r * factor))
        g = min(255, int(g * factor))
        b = min(255, int(b * factor))
        return f"#{r:02x}{g:02x}{b:02x}"
    
    def update_display(self, value=None):
        """Update the display with the current expression or provided value"""
        if value is not None:
            self.display_var.set(value)
        else:
            self.display_var.set(self.expression if self.expression else "0")
    
    def append_number(self, number):
        """Append a number to the current expression"""
        if self.expression == "0" and number == "0":
            return
            
        if self.expression == "0" or self.expression == "Error":
            self.expression = number
        else:
            self.expression += number
        self.update_display()
    
    def append_operator(self, operator):
        """Append an operator to the current expression"""
        if self.expression == "Error":
            return
            
        if not self.expression:
            if operator == "-":
                self.expression = "-"
        else:
            # Replace the last operator if there is one
            if self.expression[-1] in "+-*/":
                self.expression = self.expression[:-1] + operator
            else:
                self.expression += operator
        
        self.update_display()
    
    def add_decimal(self):
        """Add a decimal point to the current number"""
        if self.expression == "Error":
            return
            
        if not self.expression or self.expression[-1] in "+-*/":
            self.expression += "0."
        elif "." not in self.expression.split()[-1]:
            self.expression += "."
        
        self.update_display()
    
    def clear_all(self):
        """Clear the current expression"""
        self.expression = ""
        self.update_display("0")
    
    def toggle_sign(self):
        """Toggle the sign of the current number"""
        if self.expression == "Error" or not self.expression:
            return
            
        if self.expression[0] == "-":
            self.expression = self.expression[1:]
        else:
            self.expression = "-" + self.expression
        
        self.update_display()
    
    def percent(self):
        """Convert the current number to a percentage"""
        if self.expression == "Error" or not self.expression:
            return
            
        try:
            value = float(self.expression) / 100
            self.expression = str(value)
            self.update_display()
        except:
            self.expression = "Error"
            self.update_display()
    
    def calculate(self):
        """Calculate the result of the current expression"""
        if not self.expression or self.expression == "Error":
            return
            
        try:
            # Replace the display symbols with Python operators
            expr = self.expression.replace("×", "*").replace("÷", "/")
            
            # Handle percentage calculations
            if "%" in expr:
                parts = re.split(r'([+\-*/])', expr)
                for i, part in enumerate(parts):
                    if "%" in part:
                        value = float(part.strip("%")) / 100
                        if i > 0 and parts[i-1] in "*/":
                            parts[i] = str(value)
                        else:
                            parts[i] = str(float(parts[i-2]) * value / 100) if i >= 2 else str(value)
                expr = "".join(parts)
            
            # Evaluate the expression
            result = str(eval(expr))
            
            # Add to history
            self.history.insert(0, f"{self.expression} = {result}")
            if len(self.history) > 5:  # Keep only last 5 history items
                self.history.pop()
            
            # Update display
            self.expression = result
            self.update_display()
            
        except Exception as e:
            self.expression = "Error"
            self.update_display()

if __name__ == "__main__":
    app = ModernCalculator()
    app.mainloop()
