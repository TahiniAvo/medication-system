class Symptom:
    """Represents a medical symptom"""
    
    def __init__(self, symptom_id, name):
        self._id = symptom_id
        self._name = name
    
    @property
    def id(self):
        return self._id
    
    @property
    def name(self):
        return self._name
    
    def __str__(self):
        return f"Symptom {self._id}: {self._name}"
