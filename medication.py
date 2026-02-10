class Medication:
    """Represents a medication with its treatment intensities"""
    
    def __init__(self, med_id, name, intensities, price):
        self._id = med_id
        self._name = name
        self._intensities = intensities  # List of intensities for each symptom
        self._price = price
    
    @property
    def id(self):
        return self._id
    
    @property
    def name(self):
        return self._name
    
    @property
    def intensities(self):
        return self._intensities
    
    @property
    def price(self):
        return self._price
    
    def get_intensity_for_symptom(self, symptom_index):
        """Get the treatment intensity for a specific symptom"""
        if 0 <= symptom_index < len(self._intensities):
            return self._intensities[symptom_index]
        return 0
    
    def treats_symptom(self, symptom_index):
        """Check if this medication treats a given symptom"""
        return self.get_intensity_for_symptom(symptom_index) > 0
    
    def __str__(self):
        return f"{self._name} (${self._price})"
