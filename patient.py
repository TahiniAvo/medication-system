class Patient:
    """Represents a patient with their symptoms and severities"""
    
    def __init__(self, name, severities, budget):
        self._name = name
        self._severities = severities  # List where index = symptom index, value = severity
        self._budget = budget
    
    @property
    def name(self):
        return self._name
    
    @property
    def severities(self):
        return self._severities
    
    @property
    def budget(self):
        return self._budget
    
    def has_symptom(self, symptom_index):
        """Check if patient has a specific symptom"""
        if 0 <= symptom_index < len(self._severities):
            return self._severities[symptom_index] > 0
        return False
    
    def get_severity(self, symptom_index):
        """Get severity for a specific symptom"""
        if 0 <= symptom_index < len(self._severities):
            return self._severities[symptom_index]
        return 0
    
    def __str__(self):
        active_symptoms = sum(1 for s in self._severities if s > 0)
        return f"Patient {self._name} - {active_symptoms} symptoms, Budget: ${self._budget}"
