"""Export database schema information for GPT context."""

SCHEMA_STRING = """
Table: patients

Columns:
- id (INTEGER PRIMARY KEY AUTOINCREMENT): Unique patient identifier
- name (TEXT): Patient's full name
- age (INTEGER): Patient's age in years
- gender (TEXT): 'Male' or 'Female'
- city (TEXT): Pakistani city - examples: Karachi, Lahore, Islamabad, Rawalpindi, Multan, Faisalabad, Peshawar, Quetta, etc.
- smoker (INTEGER): 1 = yes, 0 = no
- employment_status (TEXT): 'Employed', 'Unemployed', or 'Retired'
- bmi (REAL): Body Mass Index, typically between 18 and 40
- diabetes (INTEGER): 1 = yes, 0 = no
- hypertension (INTEGER): 1 = yes, 0 = no
- heart_disease (INTEGER): 1 = yes, 0 = no
- income_usd (INTEGER): Annual income in USD
- education (TEXT): 'High School', 'Bachelor', 'Master', or 'PhD'
- marital_status (TEXT): 'Single', 'Married', or 'Divorced'

Example queries:
- SELECT * FROM patients WHERE age > 40 AND smoker = 1
- SELECT name, age, bmi FROM patients WHERE diabetes = 1 ORDER BY age DESC
- SELECT gender, COUNT(*) FROM patients GROUP BY gender
- SELECT * FROM patients WHERE employment_status = 'Unemployed' AND age < 30
- SELECT name, income_usd FROM patients WHERE education = 'PhD' ORDER BY income_usd DESC
"""

def get_schema():
    """Return the schema string."""
    return SCHEMA_STRING
