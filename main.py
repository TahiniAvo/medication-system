import tkinter as tk
from tkinter import ttk, messagebox
from database import Database
from catalog import Catalog
from patient import Patient
from doctor import Doctor

class MedicationApp:
    """Main GUI application for medication recommendation system"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Medication Recommendation System")
        self.root.geometry("700x650")
        self.root.configure(bg="#FFF5F7")
        
        # Initialize database and catalog
        self.db = Database()
        self.catalog = Catalog()
        
        # Load data from database
        for symptom in self.db.load_symptoms():
            self.catalog.add_symptom(symptom)
        
        for medication in self.db.load_medications():
            self.catalog.add_medication(medication)
        
        self.doctor = Doctor(self.catalog)
        
        # Store symptom inputs
        self.symptom_inputs = []
        
        # Show input page
        self.show_input_page()
    
    def show_input_page(self):
        """Display the symptom input page"""
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Main frame with padding
        main_frame = tk.Frame(self.root, bg="#FFF5F7")
        main_frame.pack(fill="both", expand=True, padx=30, pady=20)
        
        # Title
        title = tk.Label(
            main_frame,
            text="💊 Recherche de Médicaments",
            font=("Arial", 24, "bold"),
            bg="#FFF5F7",
            fg="#D63384"
        )
        title.pack(pady=(0, 10))
        
        subtitle = tk.Label(
            main_frame,
            text="Sélectionnez la gravité de vos symptômes (0-10)",
            font=("Arial", 11),
            bg="#FFF5F7",
            fg="#666"
        )
        subtitle.pack(pady=(0, 20))
        
        # Scrollable frame for symptoms
        canvas = tk.Canvas(main_frame, bg="#FFF5F7", highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg="#FFF5F7")
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Add symptom inputs
        self.symptom_inputs = []
        for symptom in self.catalog.symptoms:
            self._create_symptom_row(scrollable_frame, symptom)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Budget input
        budget_frame = tk.Frame(main_frame, bg="#FFF5F7")
        budget_frame.pack(pady=20, fill="x")
        
        budget_label = tk.Label(
            budget_frame,
            text="💰 Votre Budget (Ar):",
            font=("Arial", 12, "bold"),
            bg="#FFF5F7",
            fg="#D63384"
        )
        budget_label.pack(side="left", padx=(0, 10))
        
        self.budget_entry = tk.Entry(
            budget_frame,
            font=("Arial", 12),
            width=15,
            bg="white",
            fg="#333",
            relief="solid",
            borderwidth=1
        )
        self.budget_entry.insert(0, "50000")
        self.budget_entry.pack(side="left")
        
        # Submit button
        submit_btn = tk.Button(
            main_frame,
            text="Trouver un Traitement",
            font=("Arial", 13, "bold"),
            bg="#D63384",
            fg="white",
            activebackground="#B8256F",
            activeforeground="white",
            relief="flat",
            padx=40,
            pady=12,
            cursor="hand2",
            command=self.process_symptoms
        )
        submit_btn.pack(pady=10)
    
    def _create_symptom_row(self, parent, symptom):
        """Create a row for one symptom input"""
        row_frame = tk.Frame(parent, bg="white", relief="solid", borderwidth=1)
        row_frame.pack(fill="x", pady=5, padx=5)
        
        # Symptom name
        name_label = tk.Label(
            row_frame,
            text=symptom.name,
            font=("Arial", 11),
            bg="white",
            fg="#333",
            anchor="w",
            width=20
        )
        name_label.pack(side="left", padx=15, pady=10)
        
        # Severity dropdown
        severity_var = tk.StringVar(value="0")
        severity_dropdown = ttk.Combobox(
            row_frame,
            textvariable=severity_var,
            values=[str(i) for i in range(11)],
            state="readonly",
            width=8,
            font=("Arial", 10)
        )
        severity_dropdown.pack(side="right", padx=15, pady=10)
        
        self.symptom_inputs.append((symptom.id - 1, severity_var))
    
    def process_symptoms(self):
        """Process symptom inputs and find treatment"""
        # Get severities
        severities = [0] * len(self.catalog.symptoms)
        for index, severity_var in self.symptom_inputs:
            severities[index] = int(severity_var.get())
        
        # Check if any symptom selected
        if all(s == 0 for s in severities):
            messagebox.showwarning("Aucun Symptôme", "Veuillez sélectionner au moins un symptôme!")
            return
        
        # Get budget
        try:
            budget = float(self.budget_entry.get())
            if budget < 0:
                raise ValueError()
        except ValueError:
            messagebox.showerror("Budget Invalide", "Veuillez entrer un montant de budget valide!")
            return
        
        # Create patient
        patient = Patient("User", severities, budget)
        
        # Find all valid combinations
        all_combos = self.doctor.find_all_valid_combinations(patient)
        
        if not all_combos:
            messagebox.showerror(
                "Aucun Traitement Trouvé",
                "Désolé, aucune combinaison de médicaments ne peut traiter vos symptômes."
            )
            return
        
        # Filter by budget
        within_budget = [(combo, cost) for combo, cost in all_combos if cost <= budget]
        
        self.show_results_page(within_budget, all_combos, budget)
    
    def show_results_page(self, within_budget, all_combos, budget):
        """Display treatment recommendations"""
        # Clear window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Main frame
        main_frame = tk.Frame(self.root, bg="#FFF5F7")
        main_frame.pack(fill="both", expand=True, padx=30, pady=20)
        
        # Title
        title = tk.Label(
            main_frame,
            text="✨ Vos Options de Traitement",
            font=("Arial", 22, "bold"),
            bg="#FFF5F7",
            fg="#D63384"
        )
        title.pack(pady=(0, 20))
        
        # Results container
        results_frame = tk.Frame(main_frame, bg="#FFF5F7")
        results_frame.pack(fill="both", expand=True)
        
        if within_budget:
            # Show options within budget
            info_label = tk.Label(
                results_frame,
                text=f"💚 Options dans votre budget ({budget:.0f} Ar)",
                font=("Arial", 13, "bold"),
                bg="#FFF5F7",
                fg="#28A745"
            )
            info_label.pack(pady=(0, 15))
            
            for i, (combo, cost) in enumerate(within_budget[:5], 1):
                self._create_combo_card(results_frame, combo, cost, i)
        else:
            # Show cheapest option (out of budget)
            info_label = tk.Label(
                results_frame,
                text=f"⚠️ Aucune option dans le budget ({budget:.0f} Ar)",
                font=("Arial", 13, "bold"),
                bg="#FFF5F7",
                fg="#DC3545"
            )
            info_label.pack(pady=(0, 10))
            
            cheapest_label = tk.Label(
                results_frame,
                text="Voici l'option la moins chère disponible:",
                font=("Arial", 11),
                bg="#FFF5F7",
                fg="#666"
            )
            cheapest_label.pack(pady=(0, 15))
            
            combo, cost = all_combos[0]
            self._create_combo_card(results_frame, combo, cost, 1, out_of_budget=True)
        
        # Back button
        back_btn = tk.Button(
            main_frame,
            text="← Recommencer",
            font=("Arial", 11),
            bg="#6C757D",
            fg="white",
            activebackground="#5A6268",
            activeforeground="white",
            relief="flat",
            padx=20,
            pady=8,
            cursor="hand2",
            command=self.show_input_page
        )
        back_btn.pack(pady=20)
    
    def _create_combo_card(self, parent, combo, cost, option_num, out_of_budget=False):
        """Create a card displaying a medication combination in receipt format"""
        card_color = "#FFE5EC" if not out_of_budget else "#FFE0E0"
        
        card = tk.Frame(parent, bg=card_color, relief="solid", borderwidth=2)
        card.pack(fill="x", pady=8, padx=10)
        
        # Header
        header_frame = tk.Frame(card, bg=card_color)
        header_frame.pack(fill="x", padx=15, pady=(10, 5))
        
        option_label = tk.Label(
            header_frame,
            text=f"Option {option_num}",
            font=("Arial", 12, "bold"),
            bg=card_color,
            fg="#D63384"
        )
        option_label.pack(side="left")
        
        cost_label = tk.Label(
            header_frame,
            text=f"Total: {cost:.0f} Ar",
            font=("Arial", 14, "bold"),
            bg=card_color,
            fg="#28A745" if not out_of_budget else "#DC3545"
        )
        cost_label.pack(side="right")
        
        # Receipt table
        receipt_frame = tk.Frame(card, bg=card_color)
        receipt_frame.pack(fill="x", padx=15, pady=(5, 10))
        
        # Count medication quantities
        med_counts = {}
        for med in combo:
            if med.name not in med_counts:
                med_counts[med.name] = {'count': 0, 'price': med.price}
            med_counts[med.name]['count'] += 1
        
        # Table header
        header_row = tk.Frame(receipt_frame, bg=card_color)
        header_row.pack(fill="x", pady=(5, 3))
        
        tk.Label(
            header_row,
            text="Qté",
            font=("Arial", 9, "bold"),
            bg=card_color,
            fg="#666",
            width=5,
            anchor="w"
        ).pack(side="left")
        
        tk.Label(
            header_row,
            text="Médicament",
            font=("Arial", 9, "bold"),
            bg=card_color,
            fg="#666",
            width=25,
            anchor="w"
        ).pack(side="left")
        
        tk.Label(
            header_row,
            text="P.U.",
            font=("Arial", 9, "bold"),
            bg=card_color,
            fg="#666",
            width=10,
            anchor="e"
        ).pack(side="left")
        
        tk.Label(
            header_row,
            text="Total",
            font=("Arial", 9, "bold"),
            bg=card_color,
            fg="#666",
            width=10,
            anchor="e"
        ).pack(side="left")
        
        # Separator
        separator = tk.Frame(receipt_frame, bg="#D63384", height=1)
        separator.pack(fill="x", pady=2)
        
        # Medication rows
        for med_name, data in med_counts.items():
            row = tk.Frame(receipt_frame, bg=card_color)
            row.pack(fill="x", pady=2)
            
            # Quantity
            tk.Label(
                row,
                text=f"{data['count']}×",
                font=("Arial", 10),
                bg=card_color,
                fg="#333",
                width=5,
                anchor="w"
            ).pack(side="left")
            
            # Medication name
            tk.Label(
                row,
                text=med_name,
                font=("Arial", 10),
                bg=card_color,
                fg="#333",
                width=25,
                anchor="w"
            ).pack(side="left")
            
            # Unit price
            tk.Label(
                row,
                text=f"{data['price']:.0f} Ar",
                font=("Arial", 10),
                bg=card_color,
                fg="#666",
                width=10,
                anchor="e"
            ).pack(side="left")
            
            # Line total
            line_total = data['count'] * data['price']
            tk.Label(
                row,
                text=f"{line_total:.0f} Ar",
                font=("Arial", 10, "bold"),
                bg=card_color,
                fg="#333",
                width=10,
                anchor="e"
            ).pack(side="left")

def main():
    """Run the application"""
    root = tk.Tk()
    app = MedicationApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
