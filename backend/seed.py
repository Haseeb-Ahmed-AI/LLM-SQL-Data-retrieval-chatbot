"""Script to seed the database with 500 realistic patient records."""

import random
import sqlite3
from pathlib import Path
from database import DB_PATH, init_db

# Pakistani cities
CITIES = [
    "Karachi", "Lahore", "Islamabad", "Rawalpindi", "Multan",
    "Faisalabad", "Peshawar", "Quetta", "Sialkot", "Gujranwala",
    "Hyderabad", "Dera Ghazi Khan", "Sargodha", "Bahawalpur", "Sukkur"
]

# First names (Pakistani/South Asian)
FIRST_NAMES = [
    "Ali", "Ahmed", "Hassan", "Muhammad", "Usman", "Fatima", "Ayesha", "Zainab",
    "Sara", "Hira", "Amir", "Bilal", "Karim", "Rashid", "Hamza", "Noor",
    "Rania", "Layla", "Noreen", "Amina", "Khalid", "Saleem", "Imran", "Tariq",
    "Yasir", "Faisal", "Nasir", "Samir", "Kamal", "Jamal", "Malik", "Naveed",
    "Shahid", "Waseem", "Sohail", "Tahir", "Samina", "Habiba", "Gul", "Mina"
]

LAST_NAMES = [
    "Khan", "Ahmed", "Hassan", "Ali", "Muhammad", "Shah", "Malik", "Siddiqui",
    "Hussain", "Ibrahim", "Aziz", "Hasan", "Ghani", "Rahman", "Karim", "Amin",
    "Raza", "Baig", "Mirza", "Chaudhry", "Nawaz", "Abbasi", "Iqbal", "Rizvi",
    "Haider", "Farooq", "Saeed", "Noor", "Qadir", "Jamil", "Rashid", "Latif"
]

def generate_realistic_patients(count=500):
    """Generate realistic patient records with proper distributions."""
    patients = []
    
    for i in range(count):
        first_name = random.choice(FIRST_NAMES)
        last_name = random.choice(LAST_NAMES)
        name = f"{first_name} {last_name}"
        
        # Age: distribution skewed towards 30-70
        age = max(18, min(85, random.gauss(55, 15)))
        age = int(age)
        
        gender = random.choice(["Male", "Female"])
        
        # Smoking: more common in males (38% vs 18%)
        if gender == "Male":
            smoker = 1 if random.random() < 0.38 else 0
        else:
            smoker = 1 if random.random() < 0.18 else 0
        
        # BMI: typically 18-40
        bmi = round(random.uniform(18, 40), 1)
        
        # Disease likelihood increases with age
        age_factor = (age - 18) / 67  # Normalize to 0-1
        
        # Diabetes: more common in older patients
        diabetes = 1 if random.random() < (0.05 + age_factor * 0.25) else 0
        
        # Hypertension: more common in older patients
        hypertension = 1 if random.random() < (0.05 + age_factor * 0.30) else 0
        
        # Heart disease: more common in older patients and smokers
        heart_disease_prob = 0.02 + age_factor * 0.15
        if smoker == 1:
            heart_disease_prob += 0.10
        heart_disease = 1 if random.random() < heart_disease_prob else 0
        
        # Employment status
        employment_status = random.choice(["Employed", "Unemployed", "Retired"])
        
        # Income: employed earn more, retired less
        if employment_status == "Employed":
            income_usd = random.randint(25000, 120000)
        elif employment_status == "Unemployed":
            income_usd = random.randint(0, 15000)
        else:  # Retired
            income_usd = random.randint(10000, 50000)
        
        # Education
        education = random.choice(["High School", "Bachelor", "Master", "PhD"])
        
        # Marital status
        marital_status = random.choice(["Single", "Married", "Divorced"])
        
        city = random.choice(CITIES)
        
        patients.append((
            name, age, gender, city, smoker, employment_status, bmi,
            diabetes, hypertension, heart_disease, income_usd, education, marital_status
        ))
    
    return patients

def seed_database():
    """Create database and seed it with patient records."""
    # Initialize database structure
    init_db()
    
    # Generate patients
    patients = generate_realistic_patients(500)
    
    # Insert into database
    conn = sqlite3.connect(str(DB_PATH))
    cursor = conn.cursor()
    
    # Clear existing data if any
    cursor.execute("DELETE FROM patients")
    
    # Insert new data
    cursor.executemany("""
        INSERT INTO patients 
        (name, age, gender, city, smoker, employment_status, bmi, diabetes, 
         hypertension, heart_disease, income_usd, education, marital_status)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, patients)
    
    conn.commit()
    conn.close()
    
    print(f"✓ Database seeded successfully with {len(patients)} patient records!")
    print(f"✓ Database file: {DB_PATH}")

if __name__ == "__main__":
    seed_database()
