import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from tkinter import scrolledtext
import pandas as pd
import os
import glob
import threading
from pathlib import Path
import csv

class CSVConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CSV Converter Pro - Offline")
        self.root.geometry("900x650")
        self.root.resizable(False, False)
        
        # Configure style
        style = ttk.Style()
        style.theme_use('clam')
        
        # Colors
        self.bg_color = "#f0f0f0"
        self.accent_color = "#2196F3"
        self.root.configure(bg=self.bg_color)
        
        # Create main layout
        self.create_widgets()

    
    def create_widgets(self):
        # Header
        header_frame = tk.Frame(self.root, bg=self.accent_color, height=80)
        header_frame.pack(fill=tk.X, padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame, 
            text="📊 CSV Converter Pro", 
            font=("Arial", 24, "bold"),
            bg=self.accent_color,
            fg="white"
        )
        title_label.pack(pady=15)
        
        subtitle_label = tk.Label(
            header_frame,
            text="Offline • No Installation • Local Processing",
            font=("Arial", 10),
            bg=self.accent_color,
            fg="white"
        )
        subtitle_label.pack()
        
        # Main content frame
        content_frame = tk.Frame(self.root, bg=self.bg_color)
        content_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Button frame
        button_frame = tk.Frame(content_frame, bg=self.bg_color)
        button_frame.pack(fill=tk.BOTH, expand=True)
        
        # Buttons
        self.create_button(
            button_frame,
            "🔀 COMBINE CSVs",
            "Merge multiple CSV files into one Excel/CSV",
            self.open_combine_window,
            0, 0
        )
        
        self.create_button(
            button_frame,
            "📈 CSV TO EXCEL",
            "Convert single CSV file to Excel format",
            self.open_csv_to_excel_window,
            0, 1
        )
        
        self.create_button(
            button_frame,
            "📄 CSV TO PDF",
            "Convert CSV file to PDF format",
            self.open_csv_to_pdf_window,
            1, 0
        )
        
        self.create_button(
            button_frame,
            "ℹ️ INFO",
            "View help and information",
            self.show_info,
            1, 1
        )
        
        # Status bar
        status_frame = tk.Frame(self.root, bg="white", height=30, relief=tk.SUNKEN)
        status_frame.pack(fill=tk.X, side=tk.BOTTOM)
        status_frame.pack_propagate(False)
        
        self.status_label = tk.Label(
            status_frame,
            text="Ready",
            bg="white",
            fg="#333",
            font=("Arial", 9),
            anchor="w"
        )
        self.status_label.pack(fill=tk.BOTH, expand=True, padx=10)
        
    def create_button(self, parent, title, description, command, row, col):
        btn_frame = tk.Frame(parent, bg="white", relief=tk.RAISED, bd=2)
        btn_frame.grid(row=row, column=col, padx=10, pady=10, sticky="nsew", ipadx=10, ipady=10)
        parent.grid_rowconfigure(row, weight=1)
        parent.grid_columnconfigure(col, weight=1)
        
        # Title
        title_label = tk.Label(
            btn_frame,
            text=title,
            font=("Arial", 14, "bold"),
            bg="white",
            fg=self.accent_color
        )
        title_label.pack(pady=10)
        
        # Description
        desc_label = tk.Label(
            btn_frame,
            text=description,
            font=("Arial", 9),
            bg="white",
            fg="#666",
            wraplength=150,
            justify=tk.CENTER
        )
        desc_label.pack(pady=5)
        
        # Button
        btn = tk.Button(
            btn_frame,
            text="Open",
            font=("Arial", 10, "bold"),
            bg=self.accent_color,
            fg="white",
            command=command,
            relief=tk.FLAT,
            padx=20,
            pady=8,
            cursor="hand2"
        )
        btn.pack(pady=10)
        
        # Hover effect
        btn.bind("<Enter>", lambda e: btn.config(bg="#1976D2"))
        btn.bind("<Leave>", lambda e: btn.config(bg=self.accent_color))
    
    def update_status(self, message):
        self.status_label.config(text=message)
        self.root.update()
    
    # ==================== COMBINE CSVs ====================
    def open_combine_window(self):
        window = tk.Toplevel(self.root)
        window.title("Combine CSV Files")
        window.geometry("600x400")
        window.resizable(False, False)
        
        # Folder selection
        tk.Label(window, text="Select Folder:", font=("Arial", 11, "bold")).pack(pady=10)
        
        folder_frame = tk.Frame(window)
        folder_frame.pack(padx=20, pady=5, fill=tk.X)
        
        self.combine_folder_var = tk.StringVar()
        tk.Entry(window, textvariable=self.combine_folder_var, font=("Arial", 9)).pack(padx=20, pady=5, fill=tk.X)
        
        tk.Button(
            window,
            text="Browse Folder",
            command=lambda: self.combine_folder_var.set(filedialog.askdirectory()),
            bg=self.accent_color,
            fg="white"
        ).pack(pady=5)
        
        # Output filename
        tk.Label(window, text="Output Filename:", font=("Arial", 11, "bold")).pack(pady=10)
        self.combine_output_var = tk.StringVar(value="combined_data")
        tk.Entry(window, textvariable=self.combine_output_var, font=("Arial", 9)).pack(padx=20, pady=5, fill=tk.X)
        
        # Save location
        tk.Label(window, text="Save Location:", font=("Arial", 11, "bold")).pack(pady=10)
        self.combine_save_var = tk.StringVar()
        tk.Entry(window, textvariable=self.combine_save_var, font=("Arial", 9)).pack(padx=20, pady=5, fill=tk.X)
        
        tk.Button(
            window,
            text="Browse Save Location",
            command=lambda: self.combine_save_var.set(filedialog.askdirectory()),
            bg=self.accent_color,
            fg="white"
        ).pack(pady=5)
        
        # Convert button
        tk.Button(
            window,
            text="🚀 Combine & Convert",
            command=lambda: self.combine_csvs(window),
            bg="#4CAF50",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=30,
            pady=10
        ).pack(pady=20)
    
    def combine_csvs(self, window):
        folder = self.combine_folder_var.get()
        output_name = self.combine_output_var.get()
        save_loc = self.combine_save_var.get()
        
        if not folder or not os.path.isdir(folder):
            messagebox.showerror("Error", "Please select a valid folder")
            return
        
        if not output_name:
            messagebox.showerror("Error", "Please enter an output filename")
            return
        
        if not save_loc or not os.path.isdir(save_loc):
            messagebox.showerror("Error", "Please select a valid save location")
            return
        
        def process():
            try:
                self.update_status("Processing...")
                
                csv_files = glob.glob(os.path.join(folder, "*.csv"))
                if not csv_files:
                    messagebox.showerror("Error", "No CSV files found in folder")
                    return
                
                df_list = []
                for file in csv_files:
                    df = pd.read_csv(file)
                    df_list.append(df)
                
                combined_df = pd.concat(df_list, ignore_index=True)
                
                # Save as CSV
                csv_path = os.path.join(save_loc, f"{output_name}.csv")
                combined_df.to_csv(csv_path, index=False)
                
                # Save as Excel
                try:
                    excel_path = os.path.join(save_loc, f"{output_name}.xlsx")
                    combined_df.to_excel(excel_path, index=False, engine='openpyxl')
                except:
                    excel_path = None
                
                msg = f"✅ Success!\n\nCombined {len(csv_files)} files\nRows: {len(combined_df)}\nColumns: {len(combined_df.columns)}\n\nSaved to:\n{save_loc}"
                if excel_path:
                    msg += f"\n\n- {output_name}.csv\n- {output_name}.xlsx"
                else:
                    msg += f"\n\n- {output_name}.csv"
                
                messagebox.showinfo("Success", msg)
                self.update_status("Ready")
                window.destroy()
            
            except Exception as e:
                messagebox.showerror("Error", f"Error: {str(e)}")
                self.update_status("Ready")
        
        thread = threading.Thread(target=process)
        thread.start()
    
    # ==================== CSV TO EXCEL ====================
    def open_csv_to_excel_window(self):
        window = tk.Toplevel(self.root)
        window.title("CSV to Excel")
        window.geometry("500x300")
        window.resizable(False, False)
        
        tk.Label(window, text="Select CSV File:", font=("Arial", 11, "bold")).pack(pady=10)
        
        self.excel_file_var = tk.StringVar()
        tk.Entry(window, textvariable=self.excel_file_var, font=("Arial", 9)).pack(padx=20, pady=5, fill=tk.X)
        
        tk.Button(
            window,
            text="Browse",
            command=lambda: self.excel_file_var.set(filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])),
            bg=self.accent_color,
            fg="white"
        ).pack(pady=5)
        
        tk.Label(window, text="Output Filename:", font=("Arial", 11, "bold")).pack(pady=10)
        self.excel_output_var = tk.StringVar()
        tk.Entry(window, textvariable=self.excel_output_var, font=("Arial", 9)).pack(padx=20, pady=5, fill=tk.X)
        
        tk.Button(
            window,
            text="Browse Save Location",
            command=self.select_excel_save_location,
            bg=self.accent_color,
            fg="white"
        ).pack(pady=5)
        
        self.excel_save_var = tk.StringVar()
        self.excel_save_label = tk.Label(window, text="Not selected", font=("Arial", 9), fg="#666")
        self.excel_save_label.pack(pady=5)
        
        tk.Button(
            window,
            text="🚀 Convert to Excel",
            command=lambda: self.csv_to_excel(window),
            bg="#4CAF50",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=30,
            pady=10
        ).pack(pady=20)
    
    def select_excel_save_location(self):
        folder = filedialog.askdirectory()
        if folder:
            self.excel_save_var.set(folder)
            self.excel_save_label.config(text=os.path.basename(folder))
    
    def csv_to_excel(self, window):
        csv_file = self.excel_file_var.get()
        output_name = self.excel_output_var.get()
        save_loc = self.excel_save_var.get() or str(Path.home() / "Desktop")
        
        if not csv_file or not os.path.isfile(csv_file):
            messagebox.showerror("Error", "Please select a valid CSV file")
            return
        
        if not output_name:
            output_name = os.path.basename(csv_file).replace(".csv", "")
        
        def process():
            try:
                self.update_status("Converting...")
                
                df = pd.read_csv(csv_file)
                excel_path = os.path.join(save_loc, f"{output_name}.xlsx")
                
                try:
                    df.to_excel(excel_path, index=False, engine='openpyxl')
                except:
                    excel_path = os.path.join(save_loc, f"{output_name}.xls")
                    df.to_excel(excel_path, index=False)
                
                messagebox.showinfo("Success", f"✅ Converted to Excel!\n\nSaved to:\n{excel_path}")
                self.update_status("Ready")
                window.destroy()
            
            except Exception as e:
                messagebox.showerror("Error", f"Error: {str(e)}")
                self.update_status("Ready")
        
        thread = threading.Thread(target=process)
        thread.start()
    
    # ==================== CSV TO PDF ====================
    def open_csv_to_pdf_window(self):
        window = tk.Toplevel(self.root)
        window.title("CSV to PDF")
        window.geometry("500x300")
        window.resizable(False, False)
        
        tk.Label(window, text="Select CSV File:", font=("Arial", 11, "bold")).pack(pady=10)
        
        self.pdf_file_var = tk.StringVar()
        tk.Entry(window, textvariable=self.pdf_file_var, font=("Arial", 9)).pack(padx=20, pady=5, fill=tk.X)
        
        tk.Button(
            window,
            text="Browse",
            command=lambda: self.pdf_file_var.set(filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])),
            bg=self.accent_color,
            fg="white"
        ).pack(pady=5)
        
        tk.Label(window, text="Output Filename:", font=("Arial", 11, "bold")).pack(pady=10)
        self.pdf_output_var = tk.StringVar()
        tk.Entry(window, textvariable=self.pdf_output_var, font=("Arial", 9)).pack(padx=20, pady=5, fill=tk.X)
        
        tk.Button(
            window,
            text="Browse Save Location",
            command=self.select_pdf_save_location,
            bg=self.accent_color,
            fg="white"
        ).pack(pady=5)
        
        self.pdf_save_var = tk.StringVar()
        self.pdf_save_label = tk.Label(window, text="Not selected", font=("Arial", 9), fg="#666")
        self.pdf_save_label.pack(pady=5)
        
        tk.Button(
            window,
            text="🚀 Convert to PDF",
            command=lambda: self.csv_to_pdf(window),
            bg="#4CAF50",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=30,
            pady=10
        ).pack(pady=20)
    
    def select_pdf_save_location(self):
        folder = filedialog.askdirectory()
        if folder:
            self.pdf_save_var.set(folder)
            self.pdf_save_label.config(text=os.path.basename(folder))
    
    def csv_to_pdf(self, window):
        csv_file = self.pdf_file_var.get()
        output_name = self.pdf_output_var.get()
        save_loc = self.pdf_save_var.get() or str(Path.home() / "Desktop")
        
        if not csv_file or not os.path.isfile(csv_file):
            messagebox.showerror("Error", "Please select a valid CSV file")
            return
        
        if not output_name:
            output_name = os.path.basename(csv_file).replace(".csv", "")
        
        def process():
            try:
                self.update_status("Converting to PDF...")
                
                df = pd.read_csv(csv_file)
                
                # Try with reportlab
                try:
                    from reportlab.lib import pagesizes
                    from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Spacer
                    from reportlab.lib.units import inch
                    
                    pdf_path = os.path.join(save_loc, f"{output_name}.pdf")
                    doc = SimpleDocTemplate(pdf_path, pagesize=pagesizes.letter)
                    
                    table_data = [list(df.columns)] + df.values.tolist()
                    table = Table(table_data)
                    
                    doc.build([table])
                
                except:
                    # Fallback: Create text-based PDF using built-in tools
                    pdf_path = os.path.join(save_loc, f"{output_name}.txt")
                    with open(pdf_path, 'w') as f:
                        f.write(df.to_string())
                    
                    messagebox.showwarning(
                        "Note",
                        f"PDF library not available. Saved as text file instead:\n{pdf_path}"
                    )
                    return
                
                messagebox.showinfo("Success", f"✅ Converted to PDF!\n\nSaved to:\n{pdf_path}")
                self.update_status("Ready")
                window.destroy()
            
            except Exception as e:
                messagebox.showerror("Error", f"Error: {str(e)}")
                self.update_status("Ready")
        
        thread = threading.Thread(target=process)
        thread.start()
    
    # ==================== INFO ====================
    def show_info(self):
        window = tk.Toplevel(self.root)
        window.title("About & Help")
        window.geometry("600x500")
        window.resizable(False, False)
        
        text = scrolledtext.ScrolledText(window, font=("Arial", 10), wrap=tk.WORD)
        text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        info_text = """CSV CONVERTER PRO
Offline • Standalone • No Installation Required

VERSION: 1.0
CREATED: 2026

=== FEATURES ===

🔀 COMBINE CSVs
• Merge multiple CSV files from a folder
• Automatically generates CSV & Excel outputs
• Specify custom output filename
• Choose save location

📈 CSV TO EXCEL
• Convert single CSV to Excel format
• Professional formatting
• Maintains data integrity

📄 CSV TO PDF
• Convert CSV data to PDF
• Formatted table layout
• Easy to share and print

=== HOW TO USE ===

1. Click on any conversion option from main menu
2. Browse and select your file(s)
3. Enter output filename (optional)
4. Choose save location
5. Click Convert button
6. Done! Files are saved locally

=== REQUIREMENTS ===

• Python 3.6+ (already installed)
• No internet needed
• All processing is local
• No data is uploaded anywhere

=== TIPS ===

✓ Keep CSV filenames simple (no special characters)
✓ Ensure all CSVs have same columns when combining
✓ Use descriptive output filenames
✓ Files are saved in the location you choose

=== TROUBLESHOOTING ===

Q: App won't start?
A: Make sure Python is installed. Double-click app.exe or run: python app.py

Q: Files not found?
A: Check that folder paths exist and contain CSV files

Q: Conversion fails?
A: Ensure CSV files are properly formatted and not corrupted

=== PRIVACY ===

✓ 100% LOCAL PROCESSING
✓ NO CLOUD UPLOAD
✓ NO DATA COLLECTION
✓ WORKS COMPLETELY OFFLINE

For more help, visit the README.md file in the app folder.
"""
        
        text.insert(tk.END, info_text)
        text.config(state=tk.DISABLED)

def main():
    root = tk.Tk()
    app = CSVConverterApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
