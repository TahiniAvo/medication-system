class Doctor:
    """Finds optimal medication combinations for patients"""
    
    def __init__(self, catalog):
        self._catalog = catalog
        self._best_combo = None
        self._best_cost = float('inf')
        self._max_combo_size = 20  # Prevent infinite recursion
    
    def find_treatment(self, patient):
        """Find the cheapest medication combination for a patient"""
        # Reset best solution
        self._best_combo = None
        self._best_cost = float('inf')
        
        # Filter medications that can help this patient
        relevant_meds = self._filter_relevant_medications(patient)
        
        if not relevant_meds:
            return None, 0
        
        # Use backtracking to find cheapest combination
        self._backtrack(patient, relevant_meds, [], 0, 0)
        
        return self._best_combo, self._best_cost
    
    def _filter_relevant_medications(self, patient):
        """Get medications that treat at least one of the patient's symptoms"""
        relevant = []
        for med in self._catalog.medications:
            for i, severity in enumerate(patient.severities):
                if severity > 0 and med.treats_symptom(i):
                    relevant.append(med)
                    break
        return relevant
    
    def _backtrack(self, patient, medications, current_combo, start_index, current_cost):
        """Recursive backtracking to find all combinations"""
        # Prune: if current cost already exceeds best, stop exploring
        if current_cost >= self._best_cost:
            return
        
        # Prevent infinite recursion - limit combo size
        if len(current_combo) >= self._max_combo_size:
            return
        
        # Check if current combination covers all symptoms
        if self._covers_all_symptoms(current_combo, patient):
            if current_cost < self._best_cost:
                self._best_cost = current_cost
                self._best_combo = current_combo.copy()
            return
        
        # Try adding each remaining medication
        for i in range(start_index, len(medications)):
            med = medications[i]
            
            # Add medication to combination
            current_combo.append(med)
            new_cost = current_cost + med.price
            
            # Recurse - use i instead of i+1 to allow same med multiple times
            self._backtrack(patient, medications, current_combo, i, new_cost)
            
            # Backtrack (remove medication)
            current_combo.pop()
    
    def _covers_all_symptoms(self, combo, patient):
        """Check if a medication combination covers all patient symptoms"""
        # For each symptom the patient has
        for symptom_index, severity in enumerate(patient.severities):
            if severity > 0:
                # Calculate total intensity from all meds in combo
                total_intensity = sum(med.get_intensity_for_symptom(symptom_index) for med in combo)
                
                # If total intensity is insufficient, combination doesn't work
                if total_intensity < severity:
                    return False
        
        return True
    
    def find_all_valid_combinations(self, patient):
        """Find all valid combinations with their costs"""
        valid_combos = []
        relevant_meds = self._filter_relevant_medications(patient)
        
        if not relevant_meds:
            return []
        
        self._find_all_combos(patient, relevant_meds, [], 0, valid_combos)
        
        # Sort by cost
        valid_combos.sort(key=lambda x: x[1])
        return valid_combos
    
    def _find_all_combos(self, patient, medications, current_combo, start_index, results):
        """Find all valid combinations (not just cheapest)"""
        # Prevent infinite recursion
        if len(current_combo) >= self._max_combo_size:
            return
        
        # Check if current combination is valid
        if current_combo and self._covers_all_symptoms(current_combo, patient):
            cost = sum(med.price for med in current_combo)
            results.append((current_combo.copy(), cost))
        
        # Try adding each remaining medication
        for i in range(start_index, len(medications)):
            med = medications[i]
            current_combo.append(med)
            # Use i instead of i+1 to allow same med multiple times
            self._find_all_combos(patient, medications, current_combo, i, results)
            current_combo.pop()
