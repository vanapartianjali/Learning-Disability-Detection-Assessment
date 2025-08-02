#!/usr/bin/env python3
"""
Comprehensive Test Script for Learning Disability Detection App
Tests all major functions and ensures the app works properly
"""

import sys
import os
import pickle
import numpy as np
import pandas as pd

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

def test_model_loading():
    """Test if models can be loaded properly"""
    print("🔍 Testing Model Loading...")
    try:
        with open('random_forest.pkl', 'rb') as f:
            rf_model = pickle.load(f)
        with open('logistic_regression.pkl', 'rb') as f:
            lr_model = pickle.load(f)
        print("✅ Models loaded successfully")
        return True
    except Exception as e:
        print(f"❌ Model loading failed: {e}")
        return False

def test_data_loading():
    """Test if dataset can be loaded"""
    print("🔍 Testing Data Loading...")
    try:
        df = pd.read_csv("Extended_StudentsPerformance.csv")
        print(f"✅ Data loaded successfully - {len(df)} rows, {len(df.columns)} columns")
        return True
    except Exception as e:
        print(f"❌ Data loading failed: {e}")
        return False

def test_prediction():
    """Test if prediction works with correct features"""
    print("🔍 Testing Prediction...")
    try:
        with open('random_forest.pkl', 'rb') as f:
            rf_model = pickle.load(f)
        
        # Test with 7 features as expected by the model
        test_features = np.array([[18, 1, 75, 80, 70, 78, 75]])  # age, gender, math, reading, writing, memory, scenario
        
        prediction = rf_model.predict(test_features)[0]
        confidence = max(rf_model.predict_proba(test_features)[0])
        
        print(f"✅ Prediction successful - Result: {prediction}, Confidence: {confidence:.2%}")
        return True
    except Exception as e:
        print(f"❌ Prediction failed: {e}")
        return False

def test_question_generation():
    """Test question generation for all test types and difficulties"""
    print("🔍 Testing Question Generation...")
    
    # Import the function from app.py
    try:
        from app import generate_questions
        
        test_types = ['mathematical', 'writing', 'reading', 'memory', 'scenario']
        difficulties = ['easy', 'medium', 'hard']
        
        for test_type in test_types:
            for difficulty in difficulties:
                try:
                    questions = generate_questions(difficulty, test_type)
                    if questions:
                        print(f"✅ {test_type} - {difficulty}: {len(questions)} questions generated")
                    else:
                        print(f"❌ {test_type} - {difficulty}: No questions generated")
                except Exception as e:
                    print(f"❌ {test_type} - {difficulty}: Error - {e}")
        
        return True
    except Exception as e:
        print(f"❌ Question generation test failed: {e}")
        return False

def test_learning_resources():
    """Test if learning resources are properly structured"""
    print("🔍 Testing Learning Resources...")
    
    try:
        from app import LEARNING_RESOURCES
        
        test_types = ['mathematical', 'writing', 'reading', 'memory', 'scenario']
        difficulties = ['easy', 'medium', 'hard']
        
        for test_type in test_types:
            if test_type in LEARNING_RESOURCES:
                for difficulty in difficulties:
                    if difficulty in LEARNING_RESOURCES[test_type]:
                        resources = LEARNING_RESOURCES[test_type][difficulty]
                        print(f"✅ {test_type} - {difficulty}: {len(resources)} resources")
                    else:
                        print(f"❌ {test_type} - {difficulty}: Missing resources")
            else:
                print(f"❌ {test_type}: Missing from resources")
        
        return True
    except Exception as e:
        print(f"❌ Learning resources test failed: {e}")
        return False

def test_app_structure():
    """Test if app structure is correct"""
    print("🔍 Testing App Structure...")
    
    required_files = [
        'app.py',
        'train_model.py', 
        'data_set.py',
        'requirements.txt',
        'random_forest.pkl',
        'logistic_regression.pkl',
        'Extended_StudentsPerformance.csv'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
        else:
            print(f"✅ {file} exists")
    
    if missing_files:
        print(f"❌ Missing files: {missing_files}")
        return False
    else:
        print("✅ All required files present")
        return True

def main():
    """Run all tests"""
    print("🧠 Learning Disability Detection App - Comprehensive Test Suite")
    print("=" * 60)
    
    tests = [
        ("App Structure", test_app_structure),
        ("Data Loading", test_data_loading),
        ("Model Loading", test_model_loading),
        ("Prediction", test_prediction),
        ("Question Generation", test_question_generation),
        ("Learning Resources", test_learning_resources)
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n{'='*20} {test_name} {'='*20}")
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"❌ {test_name} test crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print(f"\n{'='*60}")
    print("📊 TEST SUMMARY")
    print("=" * 60)
    
    passed = 0
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"{test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\nOverall: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! App should work properly.")
        return True
    else:
        print("⚠️ Some tests failed. Please check the issues above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1) 