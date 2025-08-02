import pandas as pd
import numpy as np

# Step 1: Load the original dataset
input_file = "StudentsPerformance.csv"  # Make sure this file exists
df = pd.read_csv(input_file)

# Step 2: Add 'age' column (random values between 10 and 18)
df['age'] = np.random.randint(10, 19, size=len(df))

# Step 3: Add 'memory_score' column (based on reading score + noise)
df['memory_score'] = df['reading score'] + np.random.randint(-10, 10, size=len(df))
df['memory_score'] = df['memory_score'].clip(0, 100)

# Step 4: Add 'scenario_score' column (based on writing score + noise)
df['scenario_score'] = df['writing score'] + np.random.randint(-5, 10, size=len(df))
df['scenario_score'] = df['scenario_score'].clip(0, 100)

# Step 5: Define LD detection logic (LD if 2 or more scores < 40)
def check_ld(row):
    low_scores = sum([
        row['math score'] < 40,
        row['reading score'] < 40,
        row['writing score'] < 40,
        row['memory_score'] < 40,
        row['scenario_score'] < 40
    ])
    return 1 if low_scores >= 1 else 0

df['has_ld'] = df.apply(check_ld, axis=1)

# ✅ Step 6: Add unique student_id column (1, 2, 3, ...)
df.insert(0, 'student_id', range(1, len(df) + 1))

# Step 7: Save extended dataset
output_file = "Extended_StudentsPerformance.csv"
df.to_csv(output_file, index=False)
print(df.columns)
print(f"✅ Dataset extended and saved as '{output_file}' with unique student_id.")
