import sqlite3
from symptom import Symptom
from medication import Medication

class Database:
    """Handles database operations for symptoms and medications"""
    
    def __init__(self, db_name="medication_system.db"):
        self.db_name = db_name
        self._initialize_database()
    
    def _initialize_database(self):
        """Create tables and populate with sample data"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        
        # Create symptoms table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS symptoms (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL
            )
        ''')
        
        # Create medications table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS medications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                intensities TEXT NOT NULL,
                price REAL NOT NULL
            )
        ''')
        
        # Check if data already exists
        cursor.execute("SELECT COUNT(*) FROM symptoms")
        if cursor.fetchone()[0] == 0:
            self._populate_sample_data(cursor)
        
        conn.commit()
        conn.close()
    
    def _populate_sample_data(self, cursor):
        """Add sample symptoms and medications"""
        # Add symptoms
        symptoms = [
            ("Mal de tête",),
            ("Nausée",),
            ("Fièvre",),
            ("Fatigue",),
            ("Toux",),
            ("Mal de gorge",),
            ("Douleurs corporelles",)
        ]
        cursor.executemany("INSERT INTO symptoms (name) VALUES (?)", symptoms)
        
        # Add medications (intensities stored as comma-separated values)
        # Format: intensities for 7 symptoms
        # Prices in Ariary (MGA)
        medications = [
            ("Paracetamol", "8,2,7,3,0,0,5", 5500),
            ("Ibuprofen", "7,4,8,4,0,0,6", 6000),
            ("Aspirine", "6,0,6,2,0,0,4", 4500),
            ("DayQuil", "5,6,4,7,8,5,3", 12000),
            ("NyQuil", "4,5,3,9,6,4,4", 11500),
            ("Antihistaminique", "3,8,0,5,4,3,0", 8000),
            ("Sirop contre la toux", "0,2,0,1,9,7,0", 7500),
            ("Pastilles pour la gorge", "0,0,0,0,3,8,0", 4000),
            ("Vitamine C", "2,1,4,6,5,4,3", 6500),
            ("Soulagement du rhume", "4,4,5,5,7,6,2", 9000),
            ("Antidouleur Plus", "9,1,5,2,0,0,7", 7000),
            ("Médicament contre la grippe", "3,3,8,6,8,5,5", 13500),
            ("Acétaminophène", "7,0,6,3,0,0,4", 5000),
            ("Naproxène", "8,3,7,4,0,0,6", 8500),
            ("Décongestionnant", "2,6,3,4,9,6,1", 10000)
        ]
        cursor.executemany(
            "INSERT INTO medications (name, intensities, price) VALUES (?, ?, ?)",
            medications
        )
    
    def load_symptoms(self):
        """Load all symptoms from database"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("SELECT id, name FROM symptoms ORDER BY id")
        
        symptoms = []
        for row in cursor.fetchall():
            symptoms.append(Symptom(row[0], row[1]))
        
        conn.close()
        return symptoms
    
    def load_medications(self):
        """Load all medications from database"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, intensities, price FROM medications ORDER BY id")
        
        medications = []
        for row in cursor.fetchall():
            med_id = row[0]
            name = row[1]
            intensities = [int(x) for x in row[2].split(',')]
            price = row[3]
            medications.append(Medication(med_id, name, intensities, price))
        
        conn.close()
        return medications
    
    def reset_database(self):
        """Delete and recreate database"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("DROP TABLE IF EXISTS symptoms")
        cursor.execute("DROP TABLE IF EXISTS medications")
        conn.close()
        self._initialize_database()
