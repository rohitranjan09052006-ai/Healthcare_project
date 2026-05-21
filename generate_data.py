import pandas as pd
import numpy as np
import random

np.random.seed(42)
n = 500_000

diseases    = ['Diabetes', 'Hypertension', 'Heart Disease', 
               'Asthma', 'Cancer', 'Kidney Disease', 'Obesity']
blood_grps  = ['A+', 'A-', 'B+', 'B-', 'O+', 'O-', 'AB+', 'AB-']
genders     = ['Male', 'Female']
states      = ['Maharashtra', 'Delhi', 'Karnataka', 'Tamil Nadu',
               'Gujarat', 'Rajasthan', 'UP', 'West Bengal']
hospitals   = ['Apollo', 'Fortis', 'AIIMS', 'Manipal', 
               'Max', 'Narayana', 'Medanta']
outcomes    = ['Recovered', 'Ongoing', 'Critical', 'Deceased']
smoke       = ['Yes', 'No']

ages        = np.random.randint(1, 90, n)

df = pd.DataFrame({
    'Patient_ID'      : ['PAT' + str(i).zfill(6) for i in range(1, n+1)],
    'Age'             : ages,
    'Gender'          : np.random.choice(genders, n),
    'Blood_Group'     : np.random.choice(blood_grps, n),
    'Disease'         : np.random.choice(diseases, n),
    'State'           : np.random.choice(states, n),
    'Hospital'        : np.random.choice(hospitals, n),
    'Smoker'          : np.random.choice(smoke, n, p=[0.3, 0.7]),
    'Treatment_Days'  : np.random.randint(1, 120, n),
    'Treatment_Cost'  : np.round(np.random.uniform(5000, 500000, n), 2),
    'Outcome'         : np.random.choice(outcomes, n, 
                        p=[0.6, 0.25, 0.1, 0.05]),
})

# Risk score based on age & smoking
df['Risk_Score'] = np.where(
    (df['Age'] > 50) & (df['Smoker'] == 'Yes'), 'High',
    np.where(df['Age'] > 35, 'Medium', 'Low')
)

df.to_csv('healthcare_data.csv', index=False)
print(f"✅ Dataset created! Total Rows: {len(df):,}")
print(df.head())