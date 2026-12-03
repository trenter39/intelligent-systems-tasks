import tkinter as tk
from tkinter import ttk
import re

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Lab work - Variant 13")

        # Initial and min window size
        self.root.geometry("900x500")
        self.root.minsize(500, 500)

        # Color schema
        self.colors = {
            'light': {
                'bg': '#f0f0f0',
                'frame_bg': '#ffffff',
                'text': '#000000',
                'entry_bg': '#ffffff',
                'btn_bg': '#e1e1e1',
                'tab_bg': '#ffffff',
                'label_bg': None
            },
            'dark': {
                'bg': '#2d2d2d',
                'frame_bg': '#3d3d3d',
                'text': '#ffffff',
                'entry_bg': '#4d4d4d',
                'btn_bg': '#555555',
                'tab_bg': '#3d3d3d',
                'label_bg': None
            }
        }

        # Current color theme
        self.current_theme = 'light'

        # Adaptive configuration
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=0)
        self.root.rowconfigure(1, weight=1)

        # GUI components creation
        self.create_header()
        self.create_tabs()

        # Initialize colors based on current theme
        self.update_widget_colors()
    
    def task1_logic(self):
        text = self.tab1_input.get("1.0", tk.END).strip()

        def multiply_match(match):
            num1 = int(match.group(1))
            num2 = int(match.group(2))
            return str(num1 * num2)
        
        # Pattern looks for: number * number
        pattern = r'(\d+)\s*\*\s*(\d+)'
        # Replace all matches with multiply result
        result_text = re.sub(pattern, multiply_match, text)

        # Output result
        self.tab1_output.delete("1.0", tk.END)
        self.tab1_output.insert(tk.END, result_text)

    def task2_logic(self):
        # Function for text parsing into matrix
        def parse_matrix(text_widget):
            text = text_widget.get("1.0", tk.END).strip()
            if not text: return None
            try:
                return [[int(x) for x in row.split()] for row in text.split('\n')]
            except ValueError:
                return "Error"
            
        matrix_a = parse_matrix(self.tab2_input_a)
        matrix_b = parse_matrix(self.tab2_input_b)
        self.tab2_output.delete("1.0", tk.END)

        if matrix_a == "Error" or matrix_b == "Error":
            self.tab2_output.insert(tk.END, "Error: input correct numbers into matrixs.")
            return
        if not matrix_a or not matrix_b:
            self.tab2_output.insert(tk.END, "Insert data into both matrixs.")
            return

        # Check for dimensions
        rows_a, cols_a = len(matrix_a), len(matrix_a[0])
        rows_b, cols_b = len(matrix_b), len(matrix_b[0])

        if rows_a != rows_b or cols_a != cols_b:
            self.tab2_output.insert(tk.END, "Error: matrixs must have the same dimension.")
            return
        
        # Calculation sum
        result_matrix = []
        for i in range(rows_a):
            row = []
            for j in range(cols_a):
                row.append(matrix_a[i][j] + matrix_b[i][j])
            result_matrix.append(row)

        # Format result for output
        output_str = ""
        for row in result_matrix:
            output_str += " ".join(map(str, row)) + "\n"
        self.tab2_output.insert(tk.END, output_str)

    def task3_logic(self):
        text = self.tab3_input.get("1.0", tk.END).strip()
        if not text:
            self.tab3_result_label.config(text="Distinct letters count: 0")
            return
        
        cleaned_text = re.sub(r'[^a-zA-Zа-яА-ЯіІїЇєЄґҐ]', '', text).lower()

        distinct_letters_set = set(cleaned_text)

        count = len(distinct_letters_set)

        self.tab3_result_label.config(text=f"Distinct letter count: {count}")

        # Output the list of found letters
        sorted_letters = sorted(list(distinct_letters_set))
        letters_str = ", ".join(sorted_letters)
        self.tab3_output.delete("1.0", tk.END)
        self.tab3_output.insert(tk.END, f"Unique letters:\n{letters_str}")


    # Interface functions (UI)
    
    # Create header
    def create_header(self):
        self.header_frame = tk.Frame(self.root)
        self.header_frame.grid(row=0, column=0, sticky="ew")

        info_text = "Student: John Doe\nGroup: GP-39\nDepartment: Іnformation and computer technologies\nUniversity: Lviv Polytechnic National University"
        self.student_label = tk.Label(self.header_frame, text=info_text, justify="left", font=("Segoe UI", 10))
        self.student_label.pack(side="left", padx=10)

        work_desc = "Lab work: GUI Program (Variant 13)\nDoes: Replace products, Sum matrixs, Counting letters."
        self.desc_label = tk.Label(self.header_frame, text=work_desc, justify="left", font=("Segoe UI", 10, "bold"))
        self.desc_label.pack(side="left", padx=30)

        self.theme_btn = tk.Button(self.header_frame, text="Dark Mode", command=self.toggle_theme, font=("Segoe UI", 9))
        self.theme_btn.pack(side="right", padx=10)

    # Create tabs
    def create_tabs(self):
        self.tab_control = ttk.Notebook(self.root)
        self.tab_control.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        # Tab 1
        self.tab1 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab1, text="Task 1 (Numbers)")
        self.setup_tab1()

        # Tab 2
        self.tab2 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab2, text="Task 2 (Matrixs)")
        self.setup_tab2()

        # Tab 3
        self.tab3 = ttk.Frame(self.tab_control)
        self.tab_control.add(self.tab3, text="Task 3 (Letters)")
        self.setup_tab3()

    # Fill Tab 1
    def setup_tab1(self):
        self.tab1.columnconfigure(0, weight=1)
        self.tab1.rowconfigure(1, weight=1)
        self.tab1.rowconfigure(4, weight=1)

        lbl = tk.Label(self.tab1, text="Input text with statements such as '12*4':", font=("Segoe UI", 10, "bold"))
        lbl.grid(row=0, column=0, sticky="w", pady=(10, 5), padx=10)

        self.tab1_input = tk.Text(self.tab1, height=8, font=("Segoe UI", 10), wrap="word")
        self.tab1_input.grid(row=1, column=0, sticky="nsew", padx=10)

        btn = tk.Button(self.tab1, text="Calculate product", command=self.task1_logic, font=("Segoe UI", 10))
        btn.grid(row=2, column=0, pady=10)

        lbl2 = tk.Label(self.tab1, text="Result of replacement:", font=("Segoe UI", 10, "bold"))
        lbl2.grid(row=3, column=0, sticky="w", padx=10)

        self.tab1_output = tk.Text(self.tab1, height=8, font=("Segoe UI", 10), wrap="word", state="normal")
        self.tab1_output.grid(row=4, column=0, sticky="nsew", padx=10, pady=(5, 10))

    # Fill Tab 2
    def setup_tab2(self):
        self.tab2.columnconfigure(0, weight=1)
        self.tab2.columnconfigure(1, weight=1)
        self.tab2.rowconfigure(2, weight=1)
        self.tab2.rowconfigure(4, weight=1)

        tip_lbl = tk.Label(self.tab2, text="Input matrix numbers. Lines - new line, numbers - white space.", font=("Segoe UI", 9))
        tip_lbl.grid(row=0, column=0, columnspan=2, sticky="ew", pady=5)

        # Matrix A
        lbla = tk.Label(self.tab2, text="Matrix A:", font=("Segoe UI", 10, "bold"))
        lbla.grid(row=1, column=0, sticky="w", padx=10, pady=10)
        self.tab2_input_a = tk.Text(self.tab2, height=6, font=("Segoe UI", 10))
        self.tab2_input_a.grid(row=2, column=0, sticky="nsew", padx=(10, 5))

        # Matrix B
        lblb = tk.Label(self.tab2, text="Matrix B:", font=("Segoe UI", 10, "bold"))
        lblb.grid(row=1, column=1, sticky="w", padx=(5, 10))
        self.tab2_input_b = tk.Text(self.tab2, height=6, font=("Segoe UI", 10))
        self.tab2_input_b.grid(row=2, column=1, sticky="nsew", padx=(5, 10))

        btn = tk.Button(self.tab2, text="Calculate A + B", command=self.task2_logic, font=("Segoe UI", 10))
        btn.grid(row=3, column=0, columnspan=2, pady=10)

        self.tab2_output = tk.Text(self.tab2, height=6, font=("Segoe UI", 10))
        self.tab2_output.grid(row=4, column=0, columnspan=2, sticky="nsew", padx=10, pady=(0, 10))

    # Fill Tab 3
    def setup_tab3(self):
        self.tab3.columnconfigure(0, weight=1)
        self.tab3.rowconfigure(1, weight=2)
        self.tab3.rowconfigure(4, weight=1)

        lbl = tk.Label(self.tab3, text="Input string to calculate distinct letters:", font=("Segoe UI", 10, "bold"))
        lbl.grid(row=0, column=0, sticky="w", pady=(10, 5), padx=10)

        self.tab3_input = tk.Text(self.tab3, height=8, font=("Segoe UI", 10), wrap="word")
        self.tab3_input.grid(row=1, column=0, sticky="nsew", padx=10)

        btn = tk.Button(self.tab3, text="Calculate distinct letters", command=self.task3_logic, font=("Segoe UI", 10))
        btn.grid(row=2, column=0, pady=10)

        # Result label
        self.tab3_result_label = tk.Label(self.tab3, text="Count of distinct letters: 0", font=("Segoe UI", 11, "bold"), fg="blue")
        self.tab3_result_label.grid(row=3, column=0, pady=(0, 5))

        # Additional output
        self.tab3_output = tk.Text(self.tab3, height=4, font=("Segoe UI", 10), wrap="word")
        self.tab3_output.grid(row=4, column=0, sticky="nsew", padx=10, pady=(0, 10))

    # Toggle theme
    def toggle_theme(self):
        if self.current_theme == 'light':
            self.current_theme = 'dark'
            self.theme_btn.config(text="Light Mode")
        else:
            self.current_theme = 'light'
            self.theme_btn.config(text="Dark Mode")
        self.update_widget_colors()
    
    # Recursive color update for all widgets
    def update_widget_colors(self):
        c = self.colors[self.current_theme]

        # Change main window color
        self.root.config(bg=c['bg'])

        # Function that goes by all child widgets
        def set_colors_recursive(widget):
            widget_type = widget.winfo_class()

            def get_parent_bg(current_widget):
                parent = current_widget.master
                while parent is not None:
                    try:
                        return parent.cget('bg')
                    except tk.TclError:
                        parent = parent.master
                return c['bg']

            # Standard colors for Frame and Label
            if widget_type == 'Frame':
                widget.config(bg=c['bg'])

            elif widget_type == 'Label':
                widget.config(bg=get_parent_bg(widget), fg=c['text'])

            # Colors for input text boxes
            elif widget_type == 'Text':
                widget.config(bg=c['entry_bg'], fg=c['text'])

            # Colors for buttons
            elif widget_type == 'Button':
                widget.config(bg=c['btn_bg'], fg=c['text'])

            # Case for tabs
            elif widget_type == 'TNotebook':
                style = ttk.Style()
                # Change style colors for tabs
                style.theme_use('default')
                style.configure('TNotebook', background=c['bg'])
                style.configure('TNotebook.Tab', background=c['btn_bg'], foreground=c['text'])
                # Change active tab color
                style.map('TNotebook.Tab', background=[('selected', c['tab_bg'])])

            # Containers inside tabs
            elif widget_type == 'TFrame':
                pass

            for child in widget.winfo_children():
                set_colors_recursive(child)
        
        # Start update for the whole window
        set_colors_recursive(self.root)

        # Exception: make container background white in light theme
        self.tab1.config(style='')
        self.tab2.config(style='')
        self.tab3.config(style='')

if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.mainloop()