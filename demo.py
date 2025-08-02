import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

def demo_home_page():
    """Demo of the home page"""
    st.markdown("""
    # 🧠 Learning Buddy Demo
    
    ## Welcome to Learning Buddy! 🌟
    
    This is a child-friendly web application for Learning Disability detection and assessment.
    
    ### Features:
    - 🎮 **Interactive Tests**: 5 different types of learning assessments
    - 🧠 **ML-Powered Detection**: Uses trained Random Forest model
    - 🎨 **Child-Friendly Design**: Colorful, engaging interface
    - 📊 **Visual Results**: Interactive charts and achievements
    - 🏆 **Achievement System**: Badges and rewards for motivation
    
    ### Test Types:
    1. **📐 Math Test**: Arithmetic questions with multiple choice
    2. **📝 Writing Test**: Creative writing with scoring
    3. **🔊 Reading Test**: Reading fluency assessment
    4. **🧠 Memory Test**: Word recall exercises
    5. **🎭 Scenario Test**: Problem-solving scenarios
    
    ### How It Works:
    1. **Input Collection**: Age, gender, and test scores
    2. **ML Prediction**: Analyzes data for learning differences
    3. **Interactive Testing**: Fun, engaging assessment tests
    4. **Results & Analysis**: Visual feedback and recommendations
    """)

def demo_model_prediction():
    """Demo of the ML prediction system"""
    st.markdown("## 🧠 ML Prediction Demo")
    
    # Simulate user input
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### User Input")
        age = st.selectbox("Age", [10, 11, 12, 13, 14, 15, 16, 17], index=2)
        gender = st.selectbox("Gender", ["Boy", "Girl", "Other"], index=1)
        
    with col2:
        st.markdown("### Test Scores")
        math_score = st.slider("Math Score", 0, 100, 75)
        reading_score = st.slider("Reading Score", 0, 100, 80)
        writing_score = st.slider("Writing Score", 0, 100, 85)
    
    # Simulate prediction
    if st.button("🔮 Make Prediction"):
        # Simple logic for demo
        avg_score = (math_score + reading_score + writing_score) / 3
        prediction = 1 if avg_score < 60 else 0
        confidence = [0.8, 0.2] if prediction == 0 else [0.3, 0.7]
        
        st.markdown("### Prediction Results")
        
        if prediction == 1:
            st.success("🌟 Learning Differences Detected!")
            st.info("This means the child may benefit from specialized learning support.")
        else:
            st.success("🎯 Typical Learning Profile!")
            st.info("The child's learning profile appears to be within typical ranges.")
        
        # Show confidence
        st.markdown(f"**Confidence:** {max(confidence):.1%}")
        
        # Show feature importance
        st.markdown("### Feature Analysis")
        features = {
            "Math Score": math_score,
            "Reading Score": reading_score,
            "Writing Score": writing_score,
            "Age": age,
            "Gender": gender
        }
        
        fig = go.Figure(data=[
            go.Bar(
                x=list(features.keys()),
                y=list(features.values()),
                marker_color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
            )
        ])
        
        fig.update_layout(
            title="Input Features",
            xaxis_title="Features",
            yaxis_title="Values",
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)

def demo_test_examples():
    """Demo of the test types"""
    st.markdown("## 🎮 Test Examples")
    
    test_type = st.selectbox(
        "Choose a test to see an example:",
        ["Math Test", "Writing Test", "Reading Test", "Memory Test", "Scenario Test"]
    )
    
    if test_type == "Math Test":
        st.markdown("### 📐 Math Test Example")
        st.markdown("**Question:** What is 8 + 5?")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("12"):
                st.error("Try again! The answer is 13.")
        with col2:
            if st.button("13"):
                st.success("Excellent! You're a math master! 🌟")
    
    elif test_type == "Writing Test":
        st.markdown("### 📝 Writing Test Example")
        st.markdown("**Prompt:** Write about your favorite animal!")
        
        writing_sample = st.text_area(
            "Sample response:",
            "My favorite animal is a dog. Dogs are friendly and loyal pets. They love to play and go for walks. I have a golden retriever named Max who is very smart and loves to fetch balls.",
            height=150
        )
        
        word_count = len(writing_sample.split())
        st.info(f"**Word Count:** {word_count} words")
        st.success("**Score:** 85% (Good writing with details!)")
    
    elif test_type == "Reading Test":
        st.markdown("### 🔊 Reading Test Example")
        st.markdown("**Text to Read:**")
        st.markdown("> *'The quick brown fox jumps over the lazy dog.'*")
        
        st.markdown("**Self-Rating:**")
        rating = st.slider("How well did you read it?", 1, 10, 7)
        st.info(f"**Score:** {rating * 10}%")
    
    elif test_type == "Memory Test":
        st.markdown("### 🧠 Memory Test Example")
        st.markdown("**Words to Remember:**")
        st.markdown("• apple • book • cat • dog • elephant")
        
        if st.button("👁️ I've Seen the Words"):
            st.markdown("**Now type the words you remember:**")
            recalled = st.text_area("Your recalled words:")
            
            if recalled:
                words = [word.strip().lower() for word in recalled.split('\n') if word.strip()]
                correct = sum(1 for word in words if word in ['apple', 'book', 'cat', 'dog', 'elephant'])
                score = (correct / 5) * 100
                st.success(f"**Score:** {score:.0f}% ({correct}/5 words correct)")
    
    elif test_type == "Scenario Test":
        st.markdown("### 🎭 Scenario Test Example")
        st.markdown("**Scenario:** You find a lost puppy on your way to school. What would you do?")
        
        scenario_response = st.text_area(
            "Sample response:",
            "I would first check if the puppy has a collar with contact information. If not, I would ask nearby adults for help and maybe take the puppy to a safe place while we look for its owner. I would also tell my teacher about it.",
            height=150
        )
        
        word_count = len(scenario_response.split())
        st.info(f"**Word Count:** {word_count} words")
        st.success("**Score:** 90% (Great problem-solving thinking!)")

def demo_results_visualization():
    """Demo of results visualization"""
    st.markdown("## 📊 Results Visualization Demo")
    
    # Simulate test scores
    scores = {
        "Math": 85,
        "Writing": 78,
        "Reading": 92,
        "Memory": 70,
        "Scenario": 88
    }
    
    # Create bar chart
    fig = go.Figure(data=[
        go.Bar(
            x=list(scores.keys()),
            y=list(scores.values()),
            marker_color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'],
            text=[f'{score}%' for score in scores.values()],
            textposition='auto',
        )
    ])
    
    fig.update_layout(
        title="Sample Test Results",
        xaxis_title="Tests",
        yaxis_title="Score (%)",
        yaxis=dict(range=[0, 100]),
        height=500
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Show achievements
    st.markdown("### 🏅 Achievements")
    for test, score in scores.items():
        if score >= 80:
            st.markdown(f"🌟 **{test} Master!**")
        elif score >= 60:
            st.markdown(f"👍 **{test} Explorer!**")
        else:
            st.markdown(f"💪 **{test} Learner!**")

def main():
    st.set_page_config(
        page_title="Learning Buddy Demo",
        page_icon="🧠",
        layout="wide"
    )
    
    # Navigation
    page = st.sidebar.selectbox(
        "Choose a demo section:",
        ["Home", "ML Prediction", "Test Examples", "Results Visualization"]
    )
    
    if page == "Home":
        demo_home_page()
    elif page == "ML Prediction":
        demo_model_prediction()
    elif page == "Test Examples":
        demo_test_examples()
    elif page == "Results Visualization":
        demo_results_visualization()

if __name__ == "__main__":
    main() 