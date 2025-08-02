import streamlit as st
import pandas as pd
import numpy as np
import pickle
import os

def test_models():
    """Test if models can be loaded correctly"""
    try:
        with open('random_forest.pkl', 'rb') as f:
            rf_model = pickle.load(f)
        print("✅ Random Forest model loaded successfully")
        return True
    except Exception as e:
        print(f"❌ Error loading Random Forest model: {e}")
        return False

def test_data():
    """Test if dataset exists and can be loaded"""
    try:
        df = pd.read_csv("Extended_StudentsPerformance.csv")
        print(f"✅ Dataset loaded successfully with {len(df)} rows")
        return True
    except Exception as e:
        print(f"❌ Error loading dataset: {e}")
        return False

def test_prediction():
    """Test if model can make predictions"""
    try:
        with open('random_forest.pkl', 'rb') as f:
            rf_model = pickle.load(f)
        
        # Test prediction
        test_features = np.array([[1, 75, 80, 85, 12, 75, 75]])  # Female, age 12, good scores
        prediction = rf_model.predict(test_features)[0]
        confidence = rf_model.predict_proba(test_features)[0]
        
        print(f"✅ Prediction test successful")
        print(f"   Prediction: {prediction}")
        print(f"   Confidence: {confidence}")
        return True
    except Exception as e:
        print(f"❌ Error in prediction test: {e}")
        return False

def main():
    print("🧠 Learning Buddy - App Test")
    print("=" * 40)
    
    # Test models
    model_ok = test_models()
    
    # Test data
    data_ok = test_data()
    
    # Test prediction
    pred_ok = test_prediction()
    
    print("\n" + "=" * 40)
    if model_ok and data_ok and pred_ok:
        print("🎉 All tests passed! App should work correctly.")
    else:
        print("⚠️ Some tests failed. Please check the issues above.")

if __name__ == "__main__":
    main() 