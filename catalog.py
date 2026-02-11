class Catalog:
    """Manages all symptoms and medications"""
    
    def __init__(self):
        self._symptoms = []
        self._medications = []
    
    def add_symptom(self, symptom):
        """Add a symptom to the catalog"""
        self._symptoms.append(symptom)
    
    def add_medication(self, medication):
        """Add a medication to the catalog"""
        self._medications.append(medication)
    
    @property
    def symptoms(self):
        return self._symptoms
    
    @property
    def medications(self):
        return self._medications
    
    def get_symptom_by_id(self, symptom_id):
        """Find symptom by ID"""
        for symptom in self._symptoms:
            if symptom.id == symptom_id:
                return symptom
        return None
    
    def get_medication_by_id(self, med_id):
        """Find medication by ID"""
        for med in self._medications:
            if med.id == med_id:
                return med
        return None
    
    def get_medications_treating_symptom(self, symptom_index):
        """Get all medications that treat a specific symptom"""
        return [med for med in self._medications if med.treats_symptom(symptom_index)]
