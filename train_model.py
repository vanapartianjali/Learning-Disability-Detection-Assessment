import pandas as pd
import os
import pickle
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from imblearn.over_sampling import RandomOverSampler

# Step 1: Load the dataset
df = pd.read_csv("Extended_StudentsPerformance.csv")

# Step 2: Drop student_id (it's just an identifier)
df = df.drop(columns=['student_id'])

# Step 3: Encode 'gender'
df['gender'] = df['gender'].map({'male': 0, 'female': 1})

# Step 4: Define features and target
features = ['gender', 'math score', 'reading score', 'writing score',
            'age', 'memory_score', 'scenario_score']
target = 'has_ld'

X = df[features]
y = df[target]

# Step 5: Split into train and test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Step 6: Handle class imbalance
ros = RandomOverSampler(random_state=42)
X_resampled, y_resampled = ros.fit_resample(X_train, y_train)

# Create folder to store models
os.makedirs("models", exist_ok=True)

# -------------------------------------
# 🔹 Logistic Regression (with class weight)
# -------------------------------------
print("\n🔹 Training Logistic Regression")
lr_model = LogisticRegression(class_weight='balanced', max_iter=1000, random_state=42)
lr_model.fit(X_resampled, y_resampled)

lr_pred = lr_model.predict(X_test)
print("✅ Logistic Regression Accuracy:", accuracy_score(y_test, lr_pred))
print(classification_report(y_test, lr_pred))

pickle.dump(lr_model, open("logistic_regression.pkl", "wb"))

# -------------------------------------
# 🔹 Random Forest Classifier
# -------------------------------------
print("\n🔹 Training Random Forest Classifier")
rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
rf_model.fit(X_resampled, y_resampled)

rf_pred = rf_model.predict(X_test)
print("✅ Random Forest Accuracy:", accuracy_score(y_test, rf_pred))
print(classification_report(y_test, rf_pred))

pickle.dump(rf_model, open("random_forest.pkl", "wb"))

# -------------------------------------
print("\n✅ Both models trained and saved in the 'models/' folder.")

