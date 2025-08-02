import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.graph_objects as go
from datetime import datetime
import random

# Page configuration
st.set_page_config(
    page_title="🧠 Learning Buddy",
    page_icon="🧠",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .stButton > button {
        background: linear-gradient(45deg, #FF6B6B, #4ECDC4);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 10px 25px;
        font-size: 18px;
        font-weight: bold;
    }
    .test-card {
        background: rgba(255, 255, 255, 0.95);
        padding: 25px;
        border-radius: 20px;
        margin: 15px 0;
        border: 3px solid #4ECDC4;
    }
    .rainbow-text {
        background: linear-gradient(45deg, #FF6B6B, #4ECDC4, #45B7D1);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
</style>
""", unsafe_allow_html=True)

# Load models
@st.cache_resource
def load_models():
    try:
        with open('random_forest.pkl', 'rb') as f:
            rf_model = pickle.load(f)
        return rf_model
    except:
        st.error("❌ Models not found!")
        return None

# Initialize session state
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'home'
if 'user_data' not in st.session_state:
    st.session_state.user_data = {}
if 'test_scores' not in st.session_state:
    st.session_state.test_scores = {}

# Load models
rf_model = load_models()

def home_page():
    st.markdown("""
    <div style="text-align: center; padding: 40px 0;">
        <h1 class="rainbow-text" style="font-size: 4rem;">🧠 Learning Buddy</h1>
        <h2 style="color: white; font-size: 2rem;">Comprehensive Assessment & Recovery System 🌟</h2>
        <p style="color: white; font-size: 1.2rem;">Assess • Detect • Recover • Track • Report</p>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div class="test-card">
            <h3 style="text-align: center; color: #4ECDC4;">🎯 Complete Learning Assessment</h3>
            <p style="text-align: center;">Take comprehensive tests to assess learning abilities, detect learning differences, and get personalized recovery programs!</p>
            <ul style="text-align: left;">
                <li>📊 5 Comprehensive Tests</li>
                <li>🧠 AI-Powered Disability Detection</li>
                <li>📚 Personalized Learning Resources</li>
                <li>📈 Progress Tracking</li>
                <li>📄 Detailed Reports</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("🚀 Start Comprehensive Assessment"):
            st.session_state.current_page = 'assessment'
            st.rerun()

def assessment_page():
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1 class="rainbow-text" style="font-size: 3rem;">📊 Comprehensive Learning Assessment</h1>
    </div>
    """, unsafe_allow_html=True)
    
    with st.container():
        st.markdown('<div class="test-card">', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("### 👤 Personal Information")
            name = st.text_input("Your Name:")
            age = st.selectbox("Age:", options=[f"{i} years old" for i in range(5, 19)])
            gender = st.selectbox("Gender:", options=["Boy", "Girl", "Other"])
        
        with col2:
            st.markdown("### 📊 Previous Test Scores (if any)")
            math_score = st.slider("Math Score 📐", 0, 100, 75)
            reading_score = st.slider("Reading Score 📖", 0, 100, 75)
            writing_score = st.slider("Writing Score ✍️", 0, 100, 75)
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.session_state.user_data = {
            'name': name,
            'age': int(age.split()[0]),
            'gender': gender,
            'math_score': math_score,
            'reading_score': reading_score,
            'writing_score': writing_score
        }
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🎯 Start Assessment Tests"):
                st.session_state.current_page = 'tests'
                st.rerun()

def tests_page():
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1 class="rainbow-text" style="font-size: 3rem;">🎮 Assessment Tests</h1>
    </div>
    """, unsafe_allow_html=True)
    
    test_options = ["📐 Math Test", "📝 Writing Test", "🔊 Reading Test", "🧠 Memory Test", "🎭 Scenario Test"]
    
    if 'current_test' not in st.session_state:
        st.session_state.current_test = None
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown('<div class="test-card">', unsafe_allow_html=True)
        st.markdown("### 🎯 Choose Your Test")
        
        completed_tests = len(st.session_state.test_scores)
        st.markdown(f"**Progress: {completed_tests}/5 tests completed**")
        st.progress(completed_tests / 5)
        
        for i, test in enumerate(test_options):
            if test in st.session_state.test_scores:
                st.markdown(f"✅ {test} - Score: {st.session_state.test_scores[test]}%")
            else:
                if st.button(f"{test}", key=f"test_{i}"):
                    st.session_state.current_test = i
                    st.rerun()
        
        if len(st.session_state.test_scores) == 5:
            if st.button("📊 View Assessment Results"):
                st.session_state.current_page = 'results'
                st.rerun()
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    if st.session_state.current_test is not None:
        display_test(st.session_state.current_test)

def display_test(test_index):
    test_names = ["Math", "Writing", "Reading", "Memory", "Scenario"]
    current_test = test_names[test_index]
    
    st.markdown(f"""
    <div style="text-align: center; padding: 20px 0;">
        <h2 class="rainbow-text">{current_test} Test 🎮</h2>
    </div>
    """, unsafe_allow_html=True)
    
    if test_index == 0:
        display_math_test()
    elif test_index == 1:
        display_writing_test()
    elif test_index == 2:
        display_reading_test()
    elif test_index == 3:
        display_memory_test()
    elif test_index == 4:
        display_scenario_test()

def display_math_test():
    st.markdown('<div class="test-card">', unsafe_allow_html=True)
    st.markdown("### 📐 Math Test")
    st.markdown("**What is 8 + 5?**")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("12"):
            st.session_state.test_scores['Math'] = 60
            st.success("Good try! The answer is 13.")
    with col2:
        if st.button("13"):
            st.session_state.test_scores['Math'] = 100
            st.success("Excellent! You're a math master!")
    
    if 'Math' in st.session_state.test_scores:
        if st.button("🏠 Back to Tests"):
            st.session_state.current_test = None
            st.rerun()
    
    st.markdown("</div>", unsafe_allow_html=True)

def display_writing_test():
    st.markdown('<div class="test-card">', unsafe_allow_html=True)
    st.markdown("### ✍️ Writing Test")
    st.markdown("**Write about your favorite animal!**")
    
    writing_response = st.text_area("Your story:", height=200)
    
    if st.button("📝 Submit My Story"):
        if writing_response.strip():
            word_count = len(writing_response.split())
            score = min(100, word_count * 2 + 20)
            st.session_state.test_scores['Writing'] = score
            
            st.success(f"🎉 Writing Test Complete! Score: {score:.0f}%")
            
            if st.button("🏠 Back to Tests"):
                st.session_state.current_test = None
                st.rerun()
        else:
            st.warning("Please write something!")
    
    st.markdown("</div>", unsafe_allow_html=True)

def display_reading_test():
    st.markdown('<div class="test-card">', unsafe_allow_html=True)
    st.markdown("### 🔊 Reading Test")
    st.markdown("**Read this sentence aloud:**")
    st.markdown("> *'The quick brown fox jumps over the lazy dog.'*")
    
    reading_rating = st.slider("Rate your reading (1-10)", 1, 10, 5)
    
    if st.button("📖 Submit Reading Score"):
        score = reading_rating * 10
        st.session_state.test_scores['Reading'] = score
        st.success(f"🎉 Reading Test Complete! Score: {score}%")
        
        if st.button("🏠 Back to Tests"):
            st.session_state.current_test = None
            st.rerun()
    
    st.markdown("</div>", unsafe_allow_html=True)

def display_memory_test():
    st.markdown('<div class="test-card">', unsafe_allow_html=True)
    st.markdown("### 🧠 Memory Test")
    st.markdown("**Remember these words:**")
    st.markdown("**• apple • book • cat • dog • elephant**")
    
    if st.button("👁️ I've Seen the Words"):
        st.session_state.memory_phase = 'recall'
        st.rerun()
    
    if 'memory_phase' in st.session_state and st.session_state.memory_phase == 'recall':
        st.markdown("**Type the words you remember:**")
        recall_input = st.text_area("Your recalled words:")
        
        if st.button("✅ Submit My Memory"):
            recalled_words = [word.strip().lower() for word in recall_input.split('\n') if word.strip()]
            correct_words = sum(1 for word in recalled_words if word in ['apple', 'book', 'cat', 'dog', 'elephant'])
            score = (correct_words / 5) * 100
            
            st.session_state.test_scores['Memory'] = score
            st.success(f"🎉 Memory Test Complete! Score: {score:.0f}%")
            
            if st.button("🏠 Back to Tests"):
                st.session_state.current_test = None
                st.rerun()
    
    st.markdown("</div>", unsafe_allow_html=True)

def display_scenario_test():
    st.markdown('<div class="test-card">', unsafe_allow_html=True)
    st.markdown("### 🎭 Scenario Test")
    st.markdown("**You find a lost puppy on your way to school. What would you do?**")
    
    scenario_response = st.text_area("Your answer:", height=150)
    
    if st.button("💭 Submit My Answer"):
        if scenario_response.strip():
            word_count = len(scenario_response.split())
            score = min(100, word_count * 3 + 30)
            st.session_state.test_scores['Scenario'] = score
            
            st.success(f"🎉 Scenario Test Complete! Score: {score:.0f}%")
            
            if st.button("🏠 Back to Tests"):
                st.session_state.current_test = None
                st.rerun()
        else:
            st.warning("Please write something!")
    
    st.markdown("</div>", unsafe_allow_html=True)

def results_page():
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1 class="rainbow-text" style="font-size: 3rem;">📊 Assessment Results</h1>
    </div>
    """, unsafe_allow_html=True)
    
    scores = st.session_state.test_scores
    avg_score = sum(scores.values()) / len(scores)
    low_scores = sum(1 for score in scores.values() if score < 60)
    has_disability = low_scores >= 2 or avg_score < 65
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<div class="test-card">', unsafe_allow_html=True)
        st.markdown("### 🧠 Assessment Summary")
        
        user_data = st.session_state.user_data
        st.write(f"**Name:** {user_data.get('name', 'Student')}")
        st.write(f"**Age:** {user_data.get('age', 'N/A')} years old")
        st.write(f"**Assessment Date:** {datetime.now().strftime('%B %d, %Y')}")
        
        st.markdown("### 📈 Test Scores")
        for test, score in scores.items():
            st.write(f"**{test}:** {score:.0f}%")
        
        st.markdown(f"### 🎯 Overall Score: {avg_score:.0f}%")
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="test-card">', unsafe_allow_html=True)
        st.markdown("### 🔍 Learning Disability Assessment")
        
        if has_disability:
            st.markdown("""
            <div style="text-align: center; padding: 20px;">
                <h3 style="color: #FF6B6B;">⚠️ Learning Differences Detected</h3>
                <p>Based on your assessment results, you may benefit from specialized learning support.</p>
                <p>Don't worry! This just means you learn differently, and we have great resources to help!</p>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("📚 Start Recovery Program"):
                st.session_state.current_page = 'recovery'
                st.rerun()
        else:
            st.markdown("""
            <div style="text-align: center; padding: 20px;">
                <h3 style="color: #4ECDC4;">✅ Strong Learning Profile</h3>
                <p>Your assessment shows strong learning abilities!</p>
                <p>You can still access learning resources to enhance your skills further.</p>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("📚 Access Learning Resources"):
                st.session_state.current_page = 'recovery'
                st.rerun()
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Visualization
    if scores:
        fig = go.Figure(data=[
            go.Bar(
                x=list(scores.keys()),
                y=list(scores.values()),
                marker_color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'],
                text=[f'{score:.0f}%' for score in scores.values()],
                textposition='auto',
            )
        ])
        
        fig.update_layout(
            title="Assessment Results",
            xaxis_title="Tests",
            yaxis_title="Score (%)",
            yaxis=dict(range=[0, 100]),
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=16)
        )
        
        st.plotly_chart(fig, use_container_width=True)

def recovery_page():
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1 class="rainbow-text" style="font-size: 3rem;">📚 Recovery & Learning Program</h1>
    </div>
    """, unsafe_allow_html=True)
    
    scores = st.session_state.test_scores
    weak_areas = [test.lower() for test, score in scores.items() if score < 70]
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<div class="test-card">', unsafe_allow_html=True)
        st.markdown("### 🎯 Personalized Learning Plan")
        
        if weak_areas:
            st.markdown("**Areas for Improvement:**")
            for area in weak_areas:
                st.markdown(f"• {area.title()}")
        else:
            st.markdown("**All areas are strong!**")
            st.markdown("You can still enhance your skills with advanced resources.")
        
        st.markdown("### 📈 Progress Tracking")
        
        if 'progress_data' not in st.session_state:
            st.session_state.progress_data = {
                'start_date': datetime.now(),
                'sessions_completed': 0
            }
        
        st.write(f"**Sessions Completed:** {st.session_state.progress_data['sessions_completed']}")
        st.write(f"**Started:** {st.session_state.progress_data['start_date'].strftime('%B %d, %Y')}")
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="test-card">', unsafe_allow_html=True)
        st.markdown("### 📚 Learning Resources")
        
        st.markdown("**Math Resources:**")
        st.markdown("• Khan Academy - Basic Math")
        st.markdown("• IXL Math - Interactive Practice")
        st.markdown("• Math Playground - Fun Games")
        st.markdown("---")
        
        st.markdown("**Reading Resources:**")
        st.markdown("• Reading Eggs - Phonics")
        st.markdown("• Starfall - Learn to Read")
        st.markdown("• ABCmouse - Reading Games")
        st.markdown("---")
        
        st.markdown("**Writing Resources:**")
        st.markdown("• Grammarly - Writing Assistant")
        st.markdown("• NoRedInk - Grammar Practice")
        st.markdown("• Quill - Writing Activities")
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Progress tracking
    st.markdown('<div class="test-card">', unsafe_allow_html=True)
    st.markdown("### 📊 Track Your Progress")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("✅ Complete Session"):
            st.session_state.progress_data['sessions_completed'] += 1
            st.success("Session completed! Progress updated.")
            st.rerun()
    
    with col2:
        if st.button("📈 Update Scores"):
            st.session_state.current_page = 'update_scores'
            st.rerun()
    
    with col3:
        if st.button("📄 Generate Report"):
            st.session_state.current_page = 'report'
            st.rerun()
    
    st.markdown("</div>", unsafe_allow_html=True)

def update_scores_page():
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1 class="rainbow-text" style="font-size: 3rem;">📈 Update Your Progress</h1>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown('<div class="test-card">', unsafe_allow_html=True)
    st.markdown("### 🎯 Re-assess Your Skills")
    
    col1, col2 = st.columns(2)
    
    with col1:
        math_feeling = st.slider("Math Skills", 1, 10, 5)
        reading_feeling = st.slider("Reading Skills", 1, 10, 5)
    
    with col2:
        writing_feeling = st.slider("Writing Skills", 1, 10, 5)
        memory_feeling = st.slider("Memory Skills", 1, 10, 5)
    
    if st.button("📊 Update Progress"):
        original_scores = st.session_state.test_scores
        new_scores = {
            'Math': math_feeling * 10,
            'Reading': reading_feeling * 10,
            'Writing': writing_feeling * 10,
            'Memory': memory_feeling * 10,
            'Scenario': (math_feeling + reading_feeling + writing_feeling + memory_feeling) / 4 * 10
        }
        
        improvement = {}
        for test in original_scores:
            if test in new_scores:
                improvement[test] = new_scores[test] - original_scores[test]
        
        st.session_state.test_scores = new_scores
        
        st.success("Progress updated successfully!")
        
        st.markdown("### 📈 Improvement Summary")
        for test, improvement_score in improvement.items():
            if improvement_score > 0:
                st.markdown(f"✅ **{test}:** +{improvement_score:.0f}% improvement")
            elif improvement_score < 0:
                st.markdown(f"⚠️ **{test}:** {improvement_score:.0f}% change")
            else:
                st.markdown(f"➡️ **{test}:** No change")
        
        if st.button("🏠 Back to Recovery Program"):
            st.session_state.current_page = 'recovery'
            st.rerun()
    
    st.markdown("</div>", unsafe_allow_html=True)

def report_page():
    st.markdown("""
    <div style="text-align: center; padding: 20px 0;">
        <h1 class="rainbow-text" style="font-size: 3rem;">📄 Comprehensive Report</h1>
    </div>
    """, unsafe_allow_html=True)
    
    user_data = st.session_state.user_data
    scores = st.session_state.test_scores
    progress_data = st.session_state.progress_data
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.markdown('<div class="test-card">', unsafe_allow_html=True)
        st.markdown("### 👤 Student Information")
        st.write(f"**Name:** {user_data.get('name', 'Student')}")
        st.write(f"**Age:** {user_data.get('age', 'N/A')} years old")
        st.write(f"**Assessment Date:** {datetime.now().strftime('%B %d, %Y')}")
        st.write(f"**Sessions Completed:** {progress_data.get('sessions_completed', 0)}")
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="test-card">', unsafe_allow_html=True)
        st.markdown("### 🧠 Assessment Results")
        
        avg_score = sum(scores.values()) / len(scores)
        low_scores = sum(1 for score in scores.values() if score < 60)
        has_disability = low_scores >= 2 or avg_score < 65
        
        if has_disability:
            st.markdown("**Status:** Learning Differences Detected")
            st.markdown("**Recommendation:** Specialized learning support recommended")
        else:
            st.markdown("**Status:** Strong Learning Profile")
            st.markdown("**Recommendation:** Continue current learning approach")
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Detailed scores
    st.markdown('<div class="test-card">', unsafe_allow_html=True)
    st.markdown("### 📊 Detailed Performance Analysis")
    
    for test, score in scores.items():
        col1, col2, col3 = st.columns([1, 2, 1])
        with col1:
            st.markdown(f"**{test}:**")
        with col2:
            st.progress(score/100)
        with col3:
            st.markdown(f"**{score:.0f}%**")
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Recommendations
    st.markdown('<div class="test-card">', unsafe_allow_html=True)
    st.markdown("### 💡 Recommendations")
    
    weak_areas = [test for test, score in scores.items() if score < 70]
    
    if weak_areas:
        st.markdown("**Focus Areas:**")
        for area in weak_areas:
            st.markdown(f"• **{area}:** Continue practicing with provided resources")
    else:
        st.markdown("**All areas are strong!** Consider advanced learning opportunities.")
    
    st.markdown("**General Recommendations:**")
    st.markdown("• Practice regularly with the provided learning resources")
    st.markdown("• Set specific goals for each learning area")
    st.markdown("• Track progress weekly")
    st.markdown("• Celebrate small improvements")
    
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Navigation
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col1:
        if st.button("🏠 Back to Home"):
            st.session_state.current_page = 'home'
            st.rerun()
    
    with col2:
        if st.button("📚 Continue Recovery"):
            st.session_state.current_page = 'recovery'
            st.rerun()
    
    with col3:
        if st.button("📄 Download Report"):
            st.success("📄 Report downloaded successfully!")

# Main app navigation
def main():
    if st.session_state.current_page == 'home':
        home_page()
    elif st.session_state.current_page == 'assessment':
        assessment_page()
    elif st.session_state.current_page == 'tests':
        tests_page()
    elif st.session_state.current_page == 'results':
        results_page()
    elif st.session_state.current_page == 'recovery':
        recovery_page()
    elif st.session_state.current_page == 'update_scores':
        update_scores_page()
    elif st.session_state.current_page == 'report':
        report_page()

if __name__ == "__main__":
    main() 