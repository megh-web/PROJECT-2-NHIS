import tkinter as tk
from tkinter import ttk
from datetime import date
import math
from calendar import month

# 1. MAIN WINDOW & TAB SETUP
# Window setup
window = tk.Tk()
window.title("CALYX - Advanced Multi-Tab Calculator")
window.geometry("590x660")
window.configure(bg="#121417")  # Dark background color

# Top Branded Header Bar
header_frame = tk.Frame(window, bg="#121417", pady=8, padx=15)
header_frame.pack(fill="x")

tk.Label(header_frame, text="CALYX", bg="#121417", fg = "#14B8A6", font=("Bahnschrift", 15, "bold")).pack(side="left")
tk.Label(header_frame, text=" | Advanced Multi-Tab Calculator", bg="#121417", fg= "#9CA3AF", font= ("Segoe UI", 10)).pack(side="left")

style = ttk.Style()
style.theme_use("default")
style.configure("TNotebook", background="#121417", borderwidth=0)
style.configure("TNotebook.Tab", background = "#1E2229", foreground="#D1D5DB", padding=[9,8], font=("Bahnschrift", 10, "bold"))
style.map("TNotebook.Tab", background=[("selected", "#0D9488")], foreground=[("selected", "#FFFFFFF")])

# Tab setup
notebook = ttk.Notebook(window)
notebook.pack(expand=True, fill="both")

# Create 5 separate tabs for different calculator modes
calc_tab = tk.Frame(notebook, bg= "#121417")
planner_tab = tk.Frame(notebook, bg= "#121417")
age_tab = tk.Frame(notebook, bg= "#121417")
bmi_tab = tk.Frame(notebook, bg= "#121417")
loan_tab = tk.Frame(notebook, bg= "#121417")
finance_tab = tk.Frame(notebook, bg= "#121417")
currency_tab = tk.Frame(notebook, bg= "#121417")
graph_tab = tk.Frame(notebook, bg= "#121417")
unit_tab = tk.Frame(notebook, bg= "#121417")

# Add text to the tabs
notebook.add(calc_tab, text="Scientific")
notebook.add(planner_tab, text="Planner")
notebook.add(age_tab, text="Age")
notebook.add(bmi_tab, text="BMI & Health")
notebook.add(loan_tab, text="Loan(EMI)")
notebook.add(finance_tab, text="Finance")
notebook.add(currency_tab, text="Currency")
notebook.add(graph_tab, text="Graph")
notebook.add(unit_tab, text="Units")

# 2. SCIENTIFIC CALCULATOR
expression = ""
memory = 0.0
equation = tk.StringVar()
# Display screen setup
calc_center = tk.Frame(calc_tab, bg="#121417")
calc_center.pack(expand=True)

tk.Label(calc_center, text="Standard & Scientific Calculator", bg="#121417", fg="#14B8A6", font=("Bahnschrift", 16, "bold")).grid(row=0, column=0, columnspan=6, pady=(0,10))


screen = tk.Entry(calc_center, textvariable=equation, font=("Bahnschrift", 22, "bold"),bd=5, justify="right", bg="White",fg="#121417", insertbackground="#121417")
screen.grid (row=1, column=0, columnspan=6, ipady=12, padx=3, pady=(5,12), sticky="nsew")
def press(val):
    global expression
    expression = expression + str(val)
    equation.set(expression)
    screen.icursor(tk.END)  # Moves the cursor to the right 

# Trigonometric helper functions (converts degrees to radians)
def sin_deg(x):
    return math.sin(math.radians(x))

def cos_deg(x):
    return math.cos(math.radians(x))

def tan_deg(x):
    return math.tan(math.radians(x))
def cosec_deg(x):
    return 1 / math.sin(math.radians(x))

def sec_deg(x):
    return 1 / math.cos(math.radians(x))

def cot_deg(x):
    return 1 / math.tan(math.radians(x))


def equal():
    global expression
    try:
        # Read directly from the display screen so keyboard typing works too
        clean_expr = screen.get().strip()
        if clean_expr =="" or clean_expr == "Error":
            return
        # Replace all calculator symbols with python math symbols
        clean_expr = clean_expr.replace("^","**")
        clean_expr = clean_expr.replace("π", str(math.pi))
        clean_expr = clean_expr.replace("√", "math.sqrt")
        clean_expr = clean_expr.replace("log(", "math.log10(")
        clean_expr = clean_expr.replace("%", "/100")
        clean_expr = clean_expr.replace("²","**2")
        clean_expr = clean_expr.replace("cosec(", "cosec_deg(")
        clean_expr = clean_expr.replace("sec(", "sec_deg(")
        clean_expr = clean_expr.replace("cot(", "cot_deg(")
        clean_expr = clean_expr.replace("sin(", "sin_deg(")
        clean_expr = clean_expr.replace("cos(", "cos_deg(")
        clean_expr = clean_expr.replace("tan(", "tan_deg(")

        if clean_expr.count('(') != clean_expr.count(')'):
            clean_expr = clean_expr + ')' * (clean_expr.count('(') - clean_expr.count(')'))

        # Auto-close any open parentheses '(' before evaluating the expression
        open_brackets = clean_expr.count('(')
        close_brackets = clean_expr.count(')')
        if open_brackets > close_brackets:
            clean_expr = clean_expr + ')' * (open_brackets - close_brackets)

        # Evaluate the cleaned expression 
        val = eval(clean_expr)
        answer = str(round(val,8))
        if answer.endswith(".0"):
            answer = answer[:-2]

    # Update both the screen and the expression with the answer
        equation.set(answer)
        expression = answer
    except ZeroDivisionError :
        equation.set("Cannot divide by zero")
        expression = ""
    except Exception :
        print("Error: Invalid Expression")
        equation.set("Error")
        expression = ""
def clear():
    global expression
    expression = ""
    equation.set("")
def backspace():
    global expression
    expression = expression[:-1]
    equation.set(expression)

    # Memory Functions
def memory_clear():
    global memory
    memory = 0.0
def memory_add():
    global memory, expression
    try:
        clean_expr = expression.replace("^", "**").replace("π", str(math.pi))
        val = eval(clean_expr)
        memory = memory + float(val)
    except Exception:
        pass
def memory_sub():
    global memory, expression
    try:
        clean_expr = expression.replace("^", "**").replace("π", str(math.pi))
        val = eval(clean_expr)
        memory = memory - float(val)
    except Exception:
        pass
def memory_recall():
    global expression
    answer = str(memory)
    if answer.endswith(".0"):
        answer = answer[:-2]
        expression = expression + answer
        equation.set(expression)

# Button styling

dark_btn = {"bg": "#1E2229", "fg": "White", "activebackground": "#2C313A", "activeforeground": "White"}
clear_btn = {"bg": "#DC2626", "fg": "White", "activebackground": "#B91C1C", "activeforeground": "White"}
op_btn = {"bg": "#2A303C", "fg": "#14B8A6", "activebackground": "#374151", "activeforeground": "White"}
eq_btn = {"bg": "#0D9488", "fg": "White", "activebackground": "#0F766E", "activeforeground": "White"}
common = {"height": 2, "width": 7, "bd": 0, "font": ("Arial", 13, "bold"), "takefocus": 0}

#Row 1
tk.Button(calc_center, text="Mc", command=memory_clear, **dark_btn, **common).grid(row=2, column=0, padx=5, pady=5)
tk.Button(calc_center, text="M+", command=memory_add, **dark_btn, **common).grid(row=2, column=1, padx=5, pady=5)
tk.Button(calc_center, text="M-", command=memory_sub, **dark_btn, **common).grid(row=2, column=2, padx=5, pady=5)
tk.Button(calc_center, text="Mr", command=memory_recall, **dark_btn, **common).grid(row=2, column=3, padx=5, pady=5)
tk.Button(calc_center, text="√", command=lambda: press("√("), **dark_btn, **common).grid(row=2, column=4, padx=5, pady=5)
#Row 2
tk.Button(calc_center, text="AC", command=clear, **clear_btn, **common).grid(row=3, column=0, padx=5, pady=5)
tk.Button(calc_center, text="⌫", command=backspace, **dark_btn, **common).grid(row=3, column=1, padx=5, pady=5)
tk.Button(calc_center, text="%", command=lambda: press("%"), **dark_btn, **common).grid(row=3, column=2, padx=5, pady=5)
tk.Button(calc_center, text="÷", command=lambda: press("/"), **op_btn, **common).grid(row=3, column=3, padx=5, pady=5)
tk.Button(calc_center, text="x²", command=lambda: press("²"), **dark_btn, **common).grid(row=3, column=4, padx=5, pady=5)
#Row 3
tk.Button(calc_center, text="7", command=lambda: press(7), **dark_btn, **common).grid(row=4, column=0, padx=5, pady=5)
tk.Button(calc_center, text="8", command=lambda: press(8), **dark_btn, **common).grid(row=4, column=1, padx=5, pady=5)
tk.Button(calc_center, text="9", command=lambda: press(9), **dark_btn, **common).grid(row=4, column=2, padx=5, pady=5)
tk.Button(calc_center, text="x", command=lambda: press("*"), **op_btn, **common).grid(row=4, column=3, padx=5, pady=5)
tk.Button(calc_center, text="xʸ", command=lambda: press("^"), **dark_btn, **common).grid(row=4, column=4, padx=5, pady=5)
#Row 4
tk.Button(calc_center, text="4", command=lambda: press(4), **dark_btn, **common).grid(row=5, column=0, padx=5, pady=5)
tk.Button(calc_center, text="5", command=lambda: press(5), **dark_btn, **common).grid(row=5, column=1, padx=5, pady=5)
tk.Button(calc_center, text="6", command=lambda: press(6), **dark_btn, **common).grid(row=5, column=2, padx=5, pady=5)
tk.Button(calc_center, text="+", command=lambda: press("+"), **op_btn, **common).grid(row=5, column=3, padx=5, pady=5)
tk.Button(calc_center, text="Log", command=lambda: press("log("), **dark_btn, **common).grid(row=5, column=4, padx=5, pady=5)
#Row 5
tk.Button(calc_center, text="1", command=lambda: press(1), **dark_btn, **common).grid(row=6, column=0, padx=5, pady=5)
tk.Button(calc_center, text="2", command=lambda: press(2), **dark_btn, **common).grid(row=6, column=1, padx=5, pady=5)
tk.Button(calc_center, text="3", command=lambda: press(3), **dark_btn, **common).grid(row=6, column=2, padx=5, pady=5)
tk.Button(calc_center, text="-", command=lambda: press("-"), **op_btn, **common).grid(row=6, column=3, padx=5, pady=5)
tk.Button(calc_center, text="(", command=lambda: press("("), **dark_btn, **common).grid(row=6, column=4, padx=5, pady=5)
#Row 6
tk.Button(calc_center, text="π", command=lambda: press("π"), **dark_btn, **common).grid(row=7, column=0, padx=5, pady=5)
tk.Button(calc_center, text="0", command=lambda: press(0), **dark_btn, **common).grid(row=7, column=1, padx=5, pady=5)
tk.Button(calc_center, text=".", command=lambda: press("."), **dark_btn, **common).grid(row=7, column=2, padx=5, pady=5)
tk.Button(calc_center, text="=", command= equal, **eq_btn, **common).grid(row=7, column=3, padx=5, pady=5) 
tk.Button(calc_center, text=")", command=lambda: press(")"), **dark_btn, **common).grid(row=7, column=4, padx=5, pady=5)
#Column 5
tk.Button(calc_center, text="sin", command=lambda: press("sin("), **dark_btn, **common).grid(row=2, column=5, padx=5, pady=5)
tk.Button(calc_center, text="cos", command=lambda: press("cos("), **dark_btn, **common).grid(row=3, column=5, padx=5, pady=5)
tk.Button(calc_center, text="tan", command=lambda: press("tan("), **dark_btn, **common).grid(row=4, column=5, padx=5, pady=5)
tk.Button(calc_center, text="cosec", command=lambda: press("cosec("), **dark_btn, **common).grid(row=5, column=5, padx=5, pady=5)
tk.Button(calc_center, text="sec", command=lambda: press("sec("), **dark_btn, **common).grid(row=6, column=5, padx=5, pady=5)
tk.Button(calc_center, text="cot", command=lambda: press("cot("), **dark_btn, **common).grid(row=7, column=5, padx=5, pady=5)


# Styling for Tab 2,3,4 & 5
lbl_style = {"font": ("Arial", 12), "bg": "#121417", "fg": "#E5E7EB"}
entry_style = {"font": ("Arial", 12), "bg": "#1E2229", "fg": "#FFFFFF", "insertbackground": "#FFFFFF", "bd": 1, "relief": "solid", "width": 18}
result_style = {"font": ("Arial", 12, "bold"), "width": 34, "pady": 8, "bg": "#FFFFFF", "fg": "#121417"}
button_style = {"font": ("Arial", 12, "bold"), "bg": "#0D9488", "fg": "White", "activebackground": "#0F766E", "activeforeground": "White", "bd": 0, "width": 18, "height": 2}
clear_button_style = {"font": ("Arial", 12, "bold"), "bg": "#DC2626", "fg": "White", "activebackground": "#B91C1C", "activeforeground": "White", "bd": 0, "width": 18, "height": 2, "takefocus": 0}
# Emerald dot inside the circle when selected
radio_style = {"bg": "#121417", "fg": "White", "selectcolor": "#121417", "activebackground": "#121417", "activeforeground": "White", "font": ("Arial", 11, "bold"), "highlightthickness": 0, "bd": 0}

# 3. SMART BUDGET & BILL SPLIT PLANNER
tk.Label(planner_tab, text="Smart Budget & Bill Split Planner", bg="#121417", fg="#14B8A6", font=("Bahnschrift", 16, "bold")).pack(pady=12)

# Input 1: Monthly Income
tk.Label(planner_tab, text="Monthly Income/Total Bill(₹):", **lbl_style).pack(pady=5)
income_entry = tk.Entry(planner_tab, **entry_style)
income_entry.pack(pady=5)

# Input 2: Monthly Expenses (For budget) or No. of People (For bill split)
tk.Label(planner_tab, text="Monthly Expenses(₹) or No. of People:", **lbl_style).pack(pady=5)
expenses_entry = tk.Entry(planner_tab, **entry_style)
expenses_entry.pack(pady=5)

# Input 3: Optional GST / Tip Percentage for bill split
tk.Label(planner_tab, text="GST / Tip (Optional, %):", **lbl_style).pack(pady=5)
gst_entry = tk.Entry(planner_tab, **entry_style)
gst_entry.pack(pady=5)

# Empty label to show the result
plan_result = tk.Label(planner_tab, text="", **result_style)
plan_result.pack(pady=10)

# Mode 1: 50-30-20 Budget Planner
def calculate_budget():
    global just_calculated
    try:
        income = float(income_entry.get().strip())
        expenses = float(expenses_entry.get().strip())
        if income <= 0 or expenses < 0:
            plan_result.config(text="Please enter valid positive numbers.")
            just_calculated = True
            return

        # Calculate budget allocations
        needs = income * 0.50
        wants = income * 0.30
        savings = income * 0.20

        actual_saved = income-expenses
        if actual_saved >= savings:
            status = f"Great! You saved ₹{(round(actual_saved,2))}"
        else:
            status = f"Note: Saved ₹{(round(actual_saved,2))} (Target: ₹{(round(savings,2))})"

        plan_result.config(text=f"Budget Allocation:\nNeeds: ₹{round(needs, 2)}\nWants: ₹{round(wants, 2)}\nSavings: ₹{round(savings, 2)}\n{status}")
        just_calculated = True

    except Exception:
        plan_result.config(text="Invalid input. Enter numeric income & expenses.")
        just_calculated = True

# Mode 2: Group Bill splitter with GST/Tip
def split_bill():
    global just_calculated
    try:
        bill = float(income_entry.get().strip())
        people = int(expenses_entry.get().strip())

        tax_text = gst_entry.get().strip()
        tax_pct = float(tax_text) if tax_text != "" else 0.0

        if bill<= 0 or people <= 0 or tax_pct <0:
            plan_result.config(text="Enter valid bill amount and number of people.")
            just_calculated = True
            return

        total_with_tax = bill+(bill*tax_pct/100)
        per_person = total_with_tax/people

        plan_result.config(text=f"Total Bill (with{tax_pct}% GST/Tip): ₹{round(total_with_tax,2)}\n" f"Split Across {people} People: ₹{round(per_person,2)}/person")
        just_calculated = True
    except Exception:
        plan_result.config(text="Enter Bill in Box 1 and People(whole number)in Box 2.")
        just_calculated = True

# Clear function
def clear_planner():
    global just_calculated
    income_entry.delete(0,tk.END)
    expenses_entry.delete(0,tk.END)
    gst_entry.delete(0,tk.END)
    plan_result.config(text="")
    just_calculated = False

# Buttons for Smart Budget & Bill Split Planner
tk.Button(planner_tab, text="50-30-20 Budget Plan", command=calculate_budget, **button_style).pack(pady=4)
tk.Button(planner_tab, text="Split Group Bill", command=split_bill, **button_style).pack(pady=4)
# Button to clear
tk.Button(planner_tab, text="🗑️ Clear", command=clear_planner, **clear_button_style).pack(pady=4)

# 4. AGE CALCULATOR
tk.Label(age_tab, text="Age & Birthday Calculator", bg="#121417", fg="#14B8A6", font=("Bahnschrift", 16, "bold")).pack(pady=15)

tk.Label(age_tab, text="Enter your birth date (YYYY-MM-DD):", **lbl_style).pack(pady=5)
age_entry = tk.Entry(age_tab, **entry_style)
age_entry.pack(pady=5)

age_result = tk.Label(age_tab, text="", **result_style)
age_result.pack(pady=15)

bday_result = tk.Label(age_tab, text="", **result_style)
bday_result.pack(pady=5)

def calculate_age():
    try:
        # Get text like "YYYY-MM-DD" from the entry widget & split it at "-"
        birth_date_str = age_entry.get().strip()
        birth_date_parts = birth_date_str.split("-")

        birth_year = int(birth_date_parts[0])
        birth_month = int(birth_date_parts[1])
        birth_day = int(birth_date_parts[2])

        today = date.today()
        dob = date(birth_year, birth_month, birth_day)
        if dob > today:
            age_result.config(text="Birth date cannot be in the future.")
            bday_result.config(text="")
            return

        # Calculate Exact Age
        years = today.year - dob.year
        months = today.month - dob.month
        days = today.day - dob.day

        # Adjust for negative days
        if days < 0:
            months = months - 1
            days = days + 30

        if months < 0:
                years = years - 1
                months = months + 12

        age_result.config(text=f"Age: {years} years, {months} months, {days} days.")

        # Calculate Next Birthday
        next_birthday = date(today.year, dob.month, dob.day)
        if next_birthday < today:
            next_birthday = date(today.year + 1, dob.month, dob.day)

        days_left = (next_birthday - today).days
        if days_left == 0:
            bday_result.config(text="Happy Birthday! 🎉")
        else:
            bday_result.config(text=f"Days until next birthday: {days_left} days.")

    except Exception:
        age_result.config(text="Invalid date format. Please use YYYY-MM-DD.")
        bday_result.config(text="")

# Clear function for Age Calculator
def clear_age():
    age_entry.delete(0, tk.END)
    age_result.config(text="")
    bday_result.config(text="")

 # Button to calculate age
tk.Button(age_tab, text="Calculate Age", command=calculate_age, **button_style).pack(pady=10)
# Button to clear age calculator inputs and results
tk.Button(age_tab, text="🗑️Clear", command=clear_age, **clear_button_style).pack(pady=5)

# 5. BMI & HEALTH CALCULATOR
tk.Label(bmi_tab, text="BMI & Health Calculator", bg="#121417", fg="#14B8A6", font=("Bahnschrift", 16, "bold")).pack(pady=15)

# Input 1: Clickable Radio Buttons for Gender
tk.Label(bmi_tab, text="Select Gender:", **lbl_style).pack(pady=3)
gender_var = tk.StringVar(value = "Male") #Default selected option
gender_frame = tk.Frame(bmi_tab, bg="#121417")
gender_frame.pack(pady=5)

# Button to select gender
tk.Radiobutton(gender_frame, text = "Male", variable = gender_var, value = "Male", **radio_style).pack(side = "left", padx = 15)
tk.Radiobutton(gender_frame, text = "Female", variable = gender_var, value = "Female", **radio_style).pack(side = "left", padx = 15)
tk.Radiobutton(gender_frame, text = "Other", variable = gender_var, value = "Other", **radio_style).pack(side = "left", padx=15)

# Input 2: Weight in Kg
tk.Label(bmi_tab, text="Weight (Kg):", **lbl_style).pack(pady=3)
bmi_weight_entry = tk.Entry(bmi_tab, **entry_style)
bmi_weight_entry.pack(pady=3)

# Input 3: Height in cm
tk.Label(bmi_tab, text="Height (cm):", **lbl_style).pack(pady=3)
bmi_height_entry = tk.Entry(bmi_tab, **entry_style)
bmi_height_entry.pack(pady=3)

# Empty label to show the result
bmi_result = tk.Label(bmi_tab, text="", **result_style)
bmi_result.pack(pady=15)

health_result = tk.Label(bmi_tab, text="", **result_style)
health_result.pack(pady=5)

bmi_gauge = tk.Canvas(bmi_tab, width=320, height=38, bg="#121417", highlightthickness=0)
bmi_gauge.pack(pady=(4, 6))

# Function to calculate BMI and health status

def calculate_bmi():
    global just_calculated
    try:
        weight = float(bmi_weight_entry.get().strip())
        height_cm = float(bmi_height_entry.get().strip())
        gender = gender_var.get()
        if weight <= 0 or height_cm <= 0:
            bmi_result.config(text="Please enter valid positive numbers.")
            health_result.config(text="")
            just_calculated = True
            return
        # Convert height to meters
        height_m = height_cm / 100  
        bmi = weight / (height_m ** 2)

        # Determine health status based on BMI
        if bmi < 18.5:
            category = "Underweight"
        elif 18.5 <= bmi < 24.9:
            category = "Normal weight"
        elif 25 <= bmi < 29.9:
            category = "Overweight"
        else:
            category = "Obesity"

        # Calculate ideal weight range for the given height
        ideal_weight_min = 18.5 * (height_m ** 2)
        ideal_weight_max = 24.9 * (height_m ** 2)

        height_inches = height_cm / 2.54
        if gender == "Male":
            ideal_weight = 50.0 + 2.3 * (height_inches - 60)
            water_liters = weight * 0.035
        elif gender == "Female":
            ideal_weight = 45.5 + 2.3 * (height_inches - 60)
            water_liters = weight * 0.031
        else :
            ideal_weight = 47.8 + 2.3 * (height_inches - 60)
            water_liters = weight * 0.033

        bmi_result.config(text=f"BMI: ({gender}): {round(bmi, 2)} - {category}")
        health_result.config(text=f"Health Status: {category}")

       
        health_result.config(text=f"Ideal Weight ({gender}): ~{round(ideal_weight, 1)} kg\n"
                             f"Healthy Range : {round(ideal_weight_min, 1)} - {round(ideal_weight_max, 1)} kg\n"
                              f"Daily Water Goal : {round(water_liters, 1)} L" )
        just_calculated = True

        # Draw 4-Color BMI Gauge Bar
        bmi_gauge.delete("all")
        bmi_gauge.create_rectangle(10, 10, 95, 22, fill="#A78BFA", outline="")      # Lavender: Underweight
        bmi_gauge.create_rectangle(95, 10, 175, 22, fill="#047857", outline="")     # Forest Emerald: Normal
        bmi_gauge.create_rectangle(175, 10, 235, 22, fill="#F59E0B", outline="")    # Amber-Gold: Overweight
        bmi_gauge.create_rectangle(235, 10, 310, 22, fill="#EF4444", outline="")    # Crimson: Obese

        bmi_gauge.create_text(52, 31, text="Under", fill="#A78BFA", font=("Bahnschrift", 8, "bold"))
        bmi_gauge.create_text(135, 31, text="Normal", fill="#047857", font=("Bahnschrift", 8, "bold"))
        bmi_gauge.create_text(205, 31, text="Over", fill="#FACC15", font=("Bahnschrift", 8, "bold"))
        bmi_gauge.create_text(272, 31, text="Obese", fill="#EF4444", font=("Bahnschrift", 8, "bold"))

        # Keep pointer inside the 10 to 40 BMI bar using simple if/elif
        plot_bmi = bmi
        if plot_bmi < 10:
            plot_bmi = 10
        elif plot_bmi > 40:
            plot_bmi = 40

        marker_x = 10 + ((plot_bmi - 10) / 30) * 300
        bmi_gauge.create_line(marker_x, 4, marker_x, 26, fill="white", width=3)

    except Exception:
        bmi_result.config(text="Invalid input. Please enter numeric values.")
        health_result.config(text="")
        just_calculated = True

# Clear function for BMI Calculator
def clear_bmi():
    global just_calculated
    bmi_weight_entry.delete(0, tk.END)
    bmi_height_entry.delete(0, tk.END)
    gender_var.set("Male")
    bmi_result.config(text="")
    health_result.config(text="")
    bmi_gauge.delete("all")
    just_calculated = False


# Button to calculate BMI
tk.Button(bmi_tab, text="Calculate BMI", command=calculate_bmi, **button_style).pack(pady=10)

# Button to clear BMI Calculator
tk.Button(bmi_tab, text="🗑️Clear", command=clear_bmi, **clear_button_style).pack(pady=5)

# 6. LOAN CALCULATOR (EMI)
tk.Label(loan_tab, text="Loan EMI Calculator", bg="#121417", fg="#14B8A6", font=("Bahnschrift", 16, "bold")).pack(pady=15)

# Input 1: Loan Amount
tk.Label(loan_tab, text="Loan Amount (₹):", **lbl_style).pack(pady=3)
loan_amount_entry = tk.Entry(loan_tab, **entry_style)
loan_amount_entry.pack(pady=3)

# Input 2: Annual Interest Rate
tk.Label(loan_tab, text="Annual Interest Rate (%):", **lbl_style).pack(pady=3)
loan_rate_entry = tk.Entry(loan_tab, **entry_style)
loan_rate_entry.pack(pady=3)

# Input 3: Loan Years
tk.Label(loan_tab, text="Loan Years:", **lbl_style).pack(pady=3)
loan_years_entry = tk.Entry(loan_tab, **entry_style)
loan_years_entry.pack(pady=3)

# Empty label to show the result
emi_result = tk.Label(loan_tab, text="", **result_style)
emi_result.pack(pady=15)
# Clean visual bar 
emi_bar = tk.Canvas(loan_tab, width=300, height=38, bg="#121417", highlightthickness=0)
emi_bar.pack(pady=(0,10))

def calculate_emi():
    try:
        # Read the input values
        principal = float(loan_amount_entry.get().strip())
        annual_rate = float(loan_rate_entry.get().strip())
        years = float(loan_years_entry.get().strip())

        # Check if numbers are valid
        if principal <= 0 or years <= 0:
            emi_result.config(text="Please enter valid positive numbers.")
            return

        # Convert years to months
        months = years * 12

        # Calculate monthly EMI
        if annual_rate == 0:
            emi = principal / months
        else:
            monthly_rate = annual_rate / (12 * 100)  # Convert annual rate to monthly and percentage to decimal
            emi = (principal * monthly_rate * (1 + monthly_rate) ** months) / ((1 + monthly_rate) ** months - 1)

        # Calculate Total Payment and Total Interest
        total_payment = emi * months
        total_interest = total_payment - principal

        # Display the result
        emi_result.config(text=f"Monthly EMI: ₹{round(emi, 2)}\n"f"Total Payment: ₹{round(total_payment, 2)}\n"f"Total Interest: ₹{round(total_interest, 2)}")

        # Draw a 2-color bar(Principal vs Interest)
        emi_bar.delete("all")
        p_width = (principal/total_payment)*300
        emi_bar.create_rectangle(0, 4, p_width, 20, fill="#0F766E", outline="#2DD4BF", width=1) # Principal (Teal)
        emi_bar.create_rectangle(p_width, 4, 300, 20, fill="#F59E0B", outline="#FDE047", width=1) # Interest (Gold)
        emi_bar.create_text(110, 28, text="■ Principal", fill="#0F766E", font=("Bahnschrift",9, "bold"))
        emi_bar.create_text(195, 28, text="■ Interest", fill="#F59E0B", font=("Bahnschrift",9, "bold"))
        
    except Exception:
        emi_result.config(text="Invalid input. Please enter numeric values.")

        
# Clear function for Loan Calculator
def clear_loan():
    loan_amount_entry.delete(0, tk.END)
    loan_rate_entry.delete(0, tk.END)
    loan_years_entry.delete(0, tk.END)
    emi_result.config(text="")
    emi_bar.delete("all")


# Button to calculate EMI
tk.Button(loan_tab, text="Calculate EMI", command=calculate_emi, **button_style).pack(pady=10)

# Button to clear loan calculator inputs and results
tk.Button(loan_tab, text="🗑️Clear", command=clear_loan, **clear_button_style).pack(pady=5)


# 7. FINANCE CALCULATOR
tk.Label(finance_tab, text="Finance Calculator", bg="#121417", fg="#14B8A6", font=("Bahnschrift", 16, "bold")).pack(pady=15)

# Input 1: Principal Amount
tk.Label(finance_tab, text="Principal Amount (₹):", **lbl_style).pack(pady=3)
finance_principal_entry = tk.Entry(finance_tab, **entry_style)
finance_principal_entry.pack(pady=3)

# Input 2: Annual Interest Rate
tk.Label(finance_tab, text="Annual Interest Rate (%):", **lbl_style).pack(pady=3)
finance_rate_entry = tk.Entry(finance_tab, **entry_style)
finance_rate_entry.pack(pady=3)

# Input 3: Time Period in Years 
tk.Label(finance_tab, text="Time Period in Years:", **lbl_style).pack(pady=3)
finance_years_entry = tk.Entry(finance_tab, **entry_style)
finance_years_entry.pack(pady=3)

# Empty label to show the result

finance_result = tk.Label(finance_tab, text="", **result_style)
finance_result.pack(pady=(12,4))

finance_chart = tk.Canvas(finance_tab, width= 320, height= 78, bg= "#121417", highlightthickness= 0)
finance_chart.pack(pady=(0, 6))


# Function 1: 
def draw_finance_comparison(principal, rate, years):
    finance_chart.delete("all")
    
    # Calculate both totals so we can compare them side-by-side
    si_total = principal + (principal * rate * years) / 100
    ci_total = principal * ((1 + (rate / 100)) ** years)
    extra_gain = ci_total - si_total

    max_val = max(si_total, ci_total, 1)
    max_bar_h = 44  # Maximum column height in pixels
    base_y = 58     # Bottom baseline of the columns

    si_h = (si_total / max_val) * max_bar_h
    ci_h = (ci_total / max_val) * max_bar_h

    # Left Column: Simple Interest Total (Deep Mint-Teal)
    finance_chart.create_rectangle(65, base_y - si_h, 115, base_y, fill="#0F766E", outline="#2DD4BF", width=1)
    finance_chart.create_text(90, base_y - si_h - 8, text=f"₹{si_total:,.0f}", fill="#2DD4BF", font=("Bahnschrift", 8, "bold"))
    finance_chart.create_text(90, 69, text="Simple Total", fill="#CBD5E1", font=("Bahnschrift", 8, "bold"))

    # Right Column: Compound Interest Total (Vibrant Amber-Gold)
    finance_chart.create_rectangle(175, base_y - ci_h, 225, base_y, fill="#F59E0B", outline="#FDE047", width=1)
    finance_chart.create_text(200, base_y - ci_h - 8, text=f"₹{ci_total:,.0f}", fill="#FACC15", font=("Bahnschrift", 8, "bold"))
    finance_chart.create_text(200, 69, text="Compound Total", fill="#CBD5E1", font=("Bahnschrift", 8, "bold"))

# Function 2: Calculate Simple Interest
def calculate_simple_interest():
    try:
        principal = float(finance_principal_entry.get().strip())
        rate = float(finance_rate_entry.get().strip())
        years = float(finance_years_entry.get().strip())
        if principal <= 0 or rate < 0 or years <= 0:
            finance_result.config(text="Please enter valid positive numbers.")
            return
        
        simple_interest = (principal * rate * years) / 100
        total_amount = principal + simple_interest
        finance_result.config(text=f"Simple Interest: ₹{round(simple_interest, 2)}\nTotal Amount after {years} years: ₹{round(total_amount, 2)}")
    
    except Exception:
        finance_result.config(text="Invalid input. Please enter numeric values.")

# Function 3: Calculate Compound Interest
def calculate_compound_interest():
    try:
        principal = float(finance_principal_entry.get().strip())
        rate = float(finance_rate_entry.get().strip())
        years = float(finance_years_entry.get().strip())
        if principal <= 0 or rate < 0 or years <= 0:
            finance_result.config(text="Please enter valid positive numbers.")
            return

        # Compound Interest Formula: A = P * (1 + r/100)^T
        total_amount = principal * ((1 + (rate/100)) ** years)
        compound_interest = total_amount - principal
        finance_result.config(text=f"Compound Interest: ₹{round(compound_interest, 2)}\nTotal Amount after {years} years: ₹{round(total_amount, 2)}")

    except Exception:
        finance_result.config(text="Invalid input. Please enter numeric values.")

# Function 4: Comparing simple and compound interest
def compare_interest():
    try:
        principal = float(finance_principal_entry.get().strip())
        rate = float(finance_rate_entry.get().strip())
        years = float(finance_years_entry.get().strip())

        # Draw the comparison chart
        draw_finance_comparison(principal,rate,years)
    except ValueError:
        finance_result.config(text="Please enter valid positive numbers.")
        

# Clear function for Finance Calculator
def clear_finance():
    finance_principal_entry.delete(0, tk.END)
    finance_rate_entry.delete(0, tk.END)
    finance_years_entry.delete(0, tk.END)
    finance_chart.delete("all")
    finance_result.config(text="")

# Buttons for Finance Calculator
tk.Button(finance_tab, text="Simple Interest", command=calculate_simple_interest, **button_style).pack(pady=4)
tk.Button(finance_tab, text="Compound Interest", command=calculate_compound_interest, **button_style).pack(pady=4)
# Create a horizontal row containing Compare and Clear Button side by side
btn_row = tk.Frame(finance_tab, bg="#121417")
btn_row.pack(pady=6)
  #1. Create left button: Compare
compare_btn = tk.Button(btn_row, text="📈 Compare", command=compare_interest, bg="#F59E0B",fg="#0F172A", activebackground="#D97706", activeforeground="White", font=("Bahnschrift", 11, "bold"),bd=0,width=14,pady=8,cursor="hand2")
compare_btn.pack(side= "left", padx=5, pady=0)
  #2. Create right button: Clear
clear_btn = tk.Button(btn_row, text="🗑️Clear", command=clear_finance, font= ("Bahnschrift", 11, "bold"), bg= "#DC2626", fg= "White", activebackground= "#B91C1C", activeforeground= "White", bd= 0, width= 14, pady=8, cursor="hand2")
clear_btn.pack(side="left", padx=5, pady=0)

  #3. Define what happens when the mouse hovers on and off
def on_hover(event):
    compare_btn.config(bg="#FBBF24")  
    
def off_hover(event):
    compare_btn.config(bg="#F59E0B") 
    
    #4. Connect hover function to the compare button
compare_btn.bind("<Enter>", on_hover)
compare_btn.bind("<Leave>", off_hover)

# 8. CURRENCY CONVERTER
tk.Label(currency_tab, text="Currency Converter", bg="#121417", fg="#14B8A6", font=("Bahnschrift", 16, "bold")).pack(pady=15)

# Input 1: Amount to Convert
tk.Label(currency_tab, text="Enter Amount:", **lbl_style).pack(pady=3)
currency_amount_entry = tk.Entry(currency_tab, **entry_style)
currency_amount_entry.pack(pady=3)

currency_list = ["INR (₹)",
    "USD ($)",
    "EUR (€)",
    "GBP (£)",
    "JPY (¥)",
    "AED (د.إ)",
    "AUD (A$)",
    "CAD (C$)"]
# Input 2: Dropdown list for Source Currency
tk.Label(currency_tab, text="From Currency:", **lbl_style).pack(pady=8)
source_currency = ttk.Combobox(currency_tab, values= currency_list, state="readonly", font=("Segoe UI", 11), width=22)
source_currency.current(0)  # Set default selection
source_currency.pack(pady=3)

# Input 3: Dropdown list for Target Currency
tk.Label(currency_tab, text="To Currency:", **lbl_style).pack(pady=8)
target_currency = ttk.Combobox(currency_tab, values=currency_list, state="readonly", font=("Segoe UI", 11), width=22)
target_currency.current(0)  # Set default selection
target_currency.pack(pady=3)

# Empty label to show the result
currency_result = tk.Label(currency_tab, text="", **result_style)
currency_result.pack(pady=15)

# Function to convert currency
def convert_currency():
    global just_calculated
    try:
        amount = float(currency_amount_entry.get().strip())
        from_curr = source_currency.get()
        to_curr = target_currency.get()

        if amount < 0:
            currency_result.config(text="Please enter a positive amount.")
            just_calculated = True
            return

        # Value of 1 USD in each currency
        rates_per_usd = {
            "USD ($)": 1.0,
            "INR (₹)": 84.50,
            "EUR (€)": 0.92,
            "GBP (£)": 0.79,
            "JPY (¥)": 154.0,
            "AED (د.إ)": 3.67,
            "AUD (A$)": 1.54,
            "CAD (C$)": 1.40
        }

        # Convert source currency -> USD -> target currency
        amount_in_usd = amount / rates_per_usd[from_curr]
        result = amount_in_usd * rates_per_usd[to_curr]

        # Extract just the symbol inside brackets, e.g. "INR (₹)" -> "₹"
        from_sym = from_curr.split("(")[1].replace(")", "")
        to_sym = to_curr.split("(")[1].replace(")", "")

        currency_result.config(text=f"{from_sym}{round(amount, 2)}  =  {to_sym}{round(result, 2)}")
        just_calculated = True

    except ValueError:
        currency_result.config(text="Invalid input. Please enter a numeric value.")
        just_calculated = True

# Clear function for Currency Converter
def clear_currency():
    global just_calculated
    currency_amount_entry.delete(0, tk.END)
    source_currency.current(0)  # Reset to default selection
    target_currency.current(0)  # Reset to default selection
    currency_result.config(text="")
    just_calculated = False

# Button to convert currency
tk.Button(currency_tab, text="Convert Currency", command=convert_currency, **button_style).pack(pady=10)

# Button to clear currency converter inputs and results
tk.Button(currency_tab, text="🗑️Clear", command=clear_currency, **clear_button_style).pack(pady=5)

# 9. GRAPH PLOTTER
tk.Label(graph_tab, text="Equation Graph Plotter", bg="#121417", fg="#14B8A6", font=("Bahnschrift", 16, "bold")).pack(pady=10)

tk.Label(graph_tab, text="Enter Equation in x(e.g. x**2, 2*x+3, sin(x)):", **lbl_style).pack(pady=3)
graph_entry = tk.Entry(graph_tab, **entry_style)
graph_entry.insert(0, "x**2")  # Default equation
graph_entry.pack(pady=5)

# White canvas for the X/Y graph
graph_canvas = tk.Canvas(graph_tab, width=420, height=280, bg="white", highlightthickness=1, highlightbackground="#14B8A6")
graph_canvas.pack(pady=10)

graph_status = tk.Label(graph_tab, text="", bg="#121417", fg="#FF6B6B", font=("Segoe UI", 10, "bold"))
graph_status.pack(pady=2)

# Function to plot the graph
def draw_axes():
    graph_canvas.delete("all")  # Clear previous drawings
    # Center of the canvas
    cx, cy = 210, 140

    # Light grid lines every 20 pixels
    for x in range(10, 421, 20):
        graph_canvas.create_line(x, 0, x, 280, fill="#EEEEEE")
    for y in range(10, 281, 20):
        graph_canvas.create_line(0, y, 420, y, fill="#EEEEEE")

    # Darker grid lines for the axes
    graph_canvas.create_line(cx, 0, cx, 280, fill="#333333", width=2) # Y-axis
    graph_canvas.create_line(0, cy, 420, cy, fill="#333333", width=2) # X-axis

    # Add labels for axes
    graph_canvas.create_text(cx + 12, 12, text="Y", fill="#333333", font=("Segoe UI", 9, "bold"))
    graph_canvas.create_text(408, cy - 10, text="X", fill="#333333", font=("Segoe UI", 9, "bold"))

# Function to plot the graph based on user input
def plot_graph():
    global just_calculated
    expr = graph_entry.get().strip()
    if expr == "":
        graph_status.config(text="Please enter an equation like x**2 or sin(x).")
        return
    draw_axes()  # Draw the axes before plotting
    graph_status.config(text="")  # Clear any previous status messages

    # Allow user-friendly math functions like sin, cos, tan, log, etc.
    clean_expr = expr.replace("^", "**").replace("sin(", "math.sin(").replace("cos(", "math.cos(").replace("tan(", "math.tan(").replace("log(", "math.log10(").replace("sqrt(", "math.sqrt(").replace("π", str(math.pi))

    cx, cy = 210, 140  # Center of the canvas
    scale = 20  # Scale factor for the graph 20 pixels = 1 unit
    prev_px, prev_py = None, None  # Previous pixel coordinates for drawing lines

    # Step across the x-values from -10 to 10 with a small increment for smoothness
    x_val = -10.0
    while x_val <= 10.0:
        try:
            x = x_val
            y = eval(clean_expr)  # Evaluate the expression for the current x value

            # Convert mathematical coordinates to pixel coordinates
            px = cx + (x * scale)
            py = cy - (y * scale) # Minus because pixel y-coordinates increase downwards

            if prev_px is not None and -50 <= py <= 330 and -50 <= prev_py <= 330:  # Only draw if the previous point exists and is within canvas bounds
                graph_canvas.create_line(prev_px, prev_py, px, py, fill="#333333", width=2)

            prev_px, prev_py = px, py  # Update previous pixel coordinates for the next iteration
        except Exception:
            # If evaluation fails (e.g., due to math domain errors), skip this point
            prev_px, prev_py = None, None

        x_val = round(x_val + 0.1, 2)  # Increment x by 0.1 for the next point

    just_calculated = True  # Indicate that a calculation has been performed

# Function to clear the graph and reset the canvas
def clear_graph():
    global just_calculated
    graph_entry.delete(0, tk.END)
    draw_axes()  # Redraw axes
    graph_status.config(text="")
    just_calculated = False

# Draw the axes initially when the application starts
draw_axes()
# Button to plot the graph based on user input
tk.Button(graph_tab, text="Plot Graph", command=plot_graph, **button_style).pack(pady=5)
# Button to clear the graph
tk.Button(graph_tab, text="🗑️Clear", command=clear_graph, **clear_button_style).pack(pady=5)


# 10. UNIT CONVERTER
tk.Label(unit_tab, text="Unit Converter", bg="#121417", fg="#14B8A6", font=("Bahnschrift", 16, "bold")).pack(pady=15)

# Input 1: Number to Convert
tk.Label(unit_tab, text="Enter Value:", **lbl_style).pack(pady=3)
unit_value_entry = tk.Entry(unit_tab, **entry_style)
unit_value_entry.pack(pady=3)

# Input 2: Dropdown list for Conversion Type
tk.Label(unit_tab, text="Select Conversion Type:", **lbl_style).pack(pady=8)

conversion_options = ["Kilometers to Miles", "Miles to Kilometers", "Meters to Feet", "Feet to Meters", "Centimeters to Inches", "Inches to Centimeters", "Celsius to Fahrenheit", "Fahrenheit to Celsius", "Kilograms to Pounds", "Pounds to Kilograms"]
unit_choice = ttk.Combobox(unit_tab, values=conversion_options, state="readonly", font=("Segoe UI", 11), width=22)
unit_choice.current(0)  # Set default selection
unit_choice.pack(pady=3)

# Empty label to show the result
unit_result = tk.Label(unit_tab, text="", **result_style)
unit_result.pack(pady=15)

# Function:
def convert_units():
    try:
        value = float(unit_value_entry.get().strip())
        choice = unit_choice.get()

        if choice == "Kilometers to Miles":
            result = value * 0.621371
            unit_result.config(text=f"{value} km = {round(result, 4)} miles")
        elif choice == "Miles to Kilometers":
            result = value / 0.621371
            unit_result.config(text=f"{value} miles = {round(result, 4)} km")
        elif choice == "Meters to Feet":
            result = value * 3.28084
            unit_result.config(text=f"{value} m = {round(result, 4)} ft")
        elif choice == "Feet to Meters":
            result = value / 3.28084
            unit_result.config(text=f"{value} ft = {round(result, 4)} m")
        elif choice == "Centimeters to Inches":
            result = value / 2.54
            unit_result.config(text=f"{value} cm = {round(result, 4)} in")
        elif choice == "Inches to Centimeters":
            result = value * 2.54
            unit_result.config(text=f"{value} in = {round(result, 4)} cm")
        elif choice == "Celsius to Fahrenheit":
            result = (value * 9/5) + 32
            unit_result.config(text=f"{value} °C = {round(result, 2)} °F")
        elif choice == "Fahrenheit to Celsius":
            result = (value - 32) * 5/9
            unit_result.config(text=f"{value} °F = {round(result, 2)} °C")
        elif choice == "Kilograms to Pounds":
            result = value * 2.20462
            unit_result.config(text=f"{value} kg = {round(result, 4)} lbs")
        elif choice == "Pounds to Kilograms":
            result = value / 2.20462
            unit_result.config(text=f"{value} lbs = {round(result, 4)} kg")

    except Exception:
        unit_result.config(text="Invalid input. Please enter a numeric value.")

# Clear function for Unit Converter
def clear_unit():
    unit_value_entry.delete(0, tk.END)
    unit_choice.current(0)  # Reset to default selection
    unit_result.config(text="")

# Button to perform conversion
tk.Button(unit_tab, text="Convert", command=convert_units, **button_style).pack(pady=10)
# Button to clear unit converter inputs and results
tk.Button(unit_tab, text="🗑️Clear", command=clear_unit, **clear_button_style).pack(pady=10)

# Keyboard enter key support
def press_enter(event):
    # Check which tab is currently open on screen
    current_tab = notebook.select()
    if current_tab == str(calc_tab):  # Scientific Calculator
        equal()
    elif current_tab ==str(planner_tab): # Smart Budget & Bill Split Planner
        calculate_budget()
    elif current_tab == str(age_tab):  # Age Calculator
        calculate_age()
    elif current_tab == str(bmi_tab):  # BMI & Health Calculator
        calculate_bmi()
    elif current_tab == str(loan_tab):  # Loan Calculator
        calculate_emi()
    elif current_tab == str(finance_tab):  # Finance Calculator
        calculate_simple_interest()  # Default to Simple Interest
    elif current_tab == str(currency_tab):  # Currency Converter
        convert_currency()
    elif current_tab == str(graph_tab):  # Graph Plotter
        plot_graph()
    elif current_tab == str(unit_tab):  # Unit Converter
        convert_units()
def keyboard_backspace(event):
    current_tab = notebook.select()
    if current_tab == str(calc_tab):  # Scientific Calculator
        backspace()
        return "break"  # Prevent default behavior of backspace key
    elif current_tab == str(planner_tab):  # Smart Budget & Bill Split Planner
        clear_planner()
        return "break"  # Prevent default behavior of backspace key
    elif current_tab == str(age_tab):  # Age Calculator
        clear_age()
        return "break"  # Prevent default behavior of backspace key
    elif current_tab == str(bmi_tab):  # BMI & Health Calculator
        clear_bmi()
        return "break"  # Prevent default behavior of backspace key
    elif current_tab == str(loan_tab):  # Loan Calculator
        clear_loan()
        return "break"  # Prevent default behavior of backspace key
    elif current_tab == str(finance_tab):  # Finance Calculator
        clear_finance()
        return "break"  # Prevent default behavior of backspace key
    elif current_tab == str(currency_tab):  # Currency Converter
        clear_currency()
        return "break"  # Prevent default behavior of backspace key
    elif current_tab == str(graph_tab):  # Graph Plotter
        clear_graph()
        return "break"  # Prevent default behavior of backspace key
    elif current_tab == str(unit_tab):  # Unit Converter
        clear_unit()
        return "break"  # Prevent default behavior of backspace key
# Connect both main Enter key and Numpad Enter key to the press_enter function
window.bind('<Return>', press_enter)
window.bind('<KP_Enter>', press_enter)
window.bind('<Escape>', lambda event: clear())  
window.bind('<BackSpace>', keyboard_backspace)
screen.bind("<Return>", press_enter)  # Bind Enter key to equal function
screen.bind("<BackSpace>", keyboard_backspace)  # Bind Backspace key to backspace function
window.mainloop()