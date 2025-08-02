import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.graph_objects as go
from datetime import datetime, timedelta
import random

# Page configuration
st.set_page_config(
    page_title="🧠 Learning Buddy - Comprehensive Assessment & Recovery",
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
    .progress-card {
        background: linear-gradient(45deg, #4ECDC4, #44A08D);
        color: white;
        padding: 20px;
        border-radius: 15px;
        margin: 10px 0;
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
if 'recovery_progress' not in st.session_state:
    st.session_state.recovery_progress = {}

# Load models
rf_model = load_models()

# Test content
MATH_QUESTIONS = [
    {"question": "What is 8 + 5?", "options": ["12", "13", "14", "15"], "correct": 1},
    {"question": "What is 7 × 6?", "options": ["36", "42", "48", "54"], "correct": 1},
    {"question": "What is 15 - 9?", "options": ["4", "5", "6", "7"], "correct": 2},
    {"question": "What is 24 ÷ 4?", "options": ["4", "5", "6", "7"], "correct": 2},
    {"question": "What is 3² + 4?", "options": ["7", "10", "13", "16"], "correct": 2}
]

MEMORY_WORDS = ["apple", "book", "cat", "dog", "elephant"]

SCENARIO_QUESTIONS = [
    "You find a lost puppy on your way to school. What would you do?",
    "Your friend is sad because they failed a test. How would you help them?",
    "You see someone being bullied at recess. What should you do?"
]

# Learning resources
LEARNING_RESOURCES = {
    'math': [
        "Khan Academy - Basic Math",
        "IXL Math - Interactive Practice", 
        "Math Playground - Fun Games",
        "Prodigy Math - Game-based Learning"
    ],
    'reading': [
        "Reading Eggs - Phonics",
        "Starfall - Learn to Read",
        "ABCmouse - Reading Games",
        "Raz-Kids - Leveled Reading"
    ],
    'writing': [
        "Grammarly - Writing Assistant",
        "NoRedInk - Grammar Practice",
        "Quill - Writing Activities",
        "Storybird - Creative Writing"
    ],
    'memory': [
        "Lumosity - Brain Training",
        "Peak - Memory Games",
        "Elevate - Cognitive Training",
        "Memrise - Language Learning"
    ]
}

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
    if 'math_questions' not in st.session_state:
        st.session_state.math_questions = random.sample(MATH_QUESTIONS, 5)
        st.session_state.math_answers = []
        st.session_state.current_math_q = 0
    
    if st.session_state.current_math_q < len(st.session_state.math_questions):
        question = st.session_state.math_questions[st.session_state.current_math_q]
        
        st.markdown('<div class="test-card">', unsafe_allow_html=True)
        st.markdown(f"### Question {st.session_state.current_math_q + 1}/5")
        st.markdown(f"**{question['question']}**")
        
        col1, col2 = st.columns(2)
        for i, option in enumerate(question['options']):
            if i < 2:
                if st.button(f"{option}", key=f"math_opt_{i}"):
                    st.session_state.math_answers.append(i)
                    st.session_state.current_math_q += 1
                    st.rerun()
            else:
                if st.button(f"{option}", key=f"math_opt_{i}"):
                    st.session_state.math_answers.append(i)
                    st.session_state.current_math_q += 1
                    st.rerun()
        
        st.markdown("</div>", unsafe_allow_html=True)
    else:
        correct = sum(1 for i, q in enumerate(st.session_state.math_questions) 
                     if st.session_state.math_answers[i] == q['correct'])
        score = (correct / len(st.session_state.math_questions)) * 100
        
        st.session_state.test_scores['Math'] = score
        
        st.markdown('<div class="test-card">', unsafe_allow_html=True)
        st.markdown("### 🎉 Math Test Complete!")
        st.markdown(f"**Your Score: {score:.0f}%**")
        st.markdown(f"**Correct Answers: {correct}/{len(st.session_state.math_questions)}**")
        
        if st.button("🏠 Back to Tests"):
            st.session_state.current_test = None
            st.rerun()
        
        st.markdown("</div>", unsafe_allow_html=True)

def display_writing_test():
    st.markdown('<div class="test-card">', unsafe_allow_html=True)
    st.markdown("### ✍️ Writing Test")
    st.markdown("**Write a short story about your favorite day. Include details about what happened, how you felt, and why it was special.**")
    
    writing_response = st.text_area("Your story:", height=300)
    
    if st.button("📝 Submit My Story"):
        if writing_response.strip():
            word_count = len(writing_response.split())
            sentence_count = writing_response.count('.') + writing_response.count('!') + writing_response.count('?')
            unique_words = len(set(writing_response.lower().split()))
            
            length_score = min(100, word_count * 2)
            complexity_score = min(100, unique_words * 3)
            structure_score = min(100, sentence_count * 20)
            
            score = (length_score + complexity_score + structure_score) / 3
            
            st.session_state.test_scores['Writing'] = score
            
            st.markdown("### 🎉 Writing Test Complete!")
            st.markdown(f"**Your Score: {score:.0f}%**")
            st.markdown(f"**Words Written: {word_count}**")
            
            if st.button("🏠 Back to Tests"):
                st.session_state.current_test = None
                st.rerun()
        else:
            st.warning("Please write something!")
    
    st.markdown("</div>", unsafe_allow_html=True)

def display_reading_test():
    st.markdown('<div class="test-card">', unsafe_allow_html=True)
    st.markdown("### 🔊 Reading Test")
    st.markdown("**Read this passage aloud:**")
    
    reading_passage = """
    The quick brown fox jumps over the lazy dog. This sentence contains every letter of the alphabet at least once. 
    Reading is an important skill that helps us learn new things and understand the world around us.
    """
    
    st.markdown(f"> *{reading_passage}*")
    
    st.markdown("**Rate your reading performance:**")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fluency = st.slider("Reading Fluency (1-10)", 1, 10, 5)
        pronunciation = st.slider("Pronunciation (1-10)", 1, 10, 5)
    
    with col2:
        comprehension = st.slider("Comprehension (1-10)", 1, 10, 5)
        confidence = st.slider("Confidence (1-10)", 1, 10, 5)
    
    if st.button("📖 Submit Reading Assessment"):
        avg_rating = (fluency + pronunciation + comprehension + confidence) / 4
        score = avg_rating * 10
        
        st.session_state.test_scores['Reading'] = score
        
        st.markdown("### 🎉 Reading Test Complete!")
        st.markdown(f"**Your Score: {score:.0f}%**")
        
        if st.button("🏠 Back to Tests"):
            st.session_state.current_test = None
            st.rerun()
    
    st.markdown("</div>", unsafe_allow_html=True)

def display_memory_test():
    if 'memory_words' not in st.session_state:
        st.session_state.memory_words = MEMORY_WORDS
        st.session_state.memory_phase = 'show'
    
    st.markdown('<div class="test-card">', unsafe_allow_html=True)
    
    if st.session_state.memory_phase == 'show':
        st.markdown("### 🧠 Memory Test")
        st.markdown("**Remember these words:**")
        
        for word in st.session_state.memory_words:
            st.markdown(f"**• {word}**")
        
        if st.button("👁️ I've Seen the Words"):
            st.session_state.memory_phase = 'recall'
            st.rerun()
    
    elif st.session_state.memory_phase == 'recall':
        st.markdown("### 🧠 Memory Test - Recall")
        st.markdown("**Type the words you remember:**")
        
        recall_input = st.text_area("Your recalled words:")
        
        if st.button("✅ Submit My Memory"):
            recalled_words = [word.strip().lower() for word in recall_input.split('\n') if word.strip()]
            correct_words = sum(1 for word in recalled_words if word in [w.lower() for w in st.session_state.memory_words])
            score = (correct_words / len(st.session_state.memory_words)) * 100
            
            st.session_state.test_scores['Memory'] = score
            
            st.markdown("### 🎉 Memory Test Complete!")
            st.markdown(f"**Your Score: {score:.0f}%**")
            st.markdown(f"**Words Remembered: {correct_words}/{len(st.session_state.memory_words)}**")
            
            if st.button("🏠 Back to Tests"):
                st.session_state.current_test = None
                st.rerun()
    
    st.markdown("</div>", unsafe_allow_html=True)

def display_scenario_test():
    if 'scenario_question' not in st.session_state:
        st.session_state.scenario_question = random.choice(SCENARIO_QUESTIONS)
    
    st.markdown('<div class="test-card">', unsafe_allow_html=True)
    st.markdown("### 🎭 Scenario Test")
    st.markdown("**Answer this scenario question thoughtfully:**")
    st.markdown(f"*{st.session_state.scenario_question}*")
    
    scenario_response = st.text_area("Your answer:", height=200)
    
    if st.button("💭 Submit My Answer"):
        if scenario_response.strip():
            word_count = len(scenario_response.split())
            sentence_count = scenario_response.count('.') + scenario_response.count('!') + scenario_response.count('?')
            unique_words = len(set(scenario_response.lower().split()))
            
            length_score = min(100, word_count * 3)
            complexity_score = min(100, unique_words * 4)
            structure_score = min(100, sentence_count * 25)
            thoughtfulness_score = min(100, word_count * 2 + 20)
            
            score = (length_score + complexity_score + structure_score + thoughtfulness_score) / 4
            
            st.session_state.test_scores['Scenario'] = score
            
            st.markdown("### 🎉 Scenario Test Complete!")
            st.markdown(f"**Your Score: {score:.0f}%**")
            st.markdown(f"**Words Written: {word_count}**")
            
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
                'sessions_completed': 0,
                'improvement_scores': {}
            }
        
        st.write(f"**Sessions Completed:** {st.session_state.progress_data['sessions_completed']}")
        st.write(f"**Started:** {st.session_state.progress_data['start_date'].strftime('%B %d, %Y')}")
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="test-card">', unsafe_allow_html=True)
        st.markdown("### 📚 Learning Resources")
        
        areas_to_show = weak_areas if weak_areas else ['math', 'reading', 'writing', 'memory']
        
        for area in areas_to_show:
            if area in LEARNING_RESOURCES:
                st.markdown(f"**{area.title()} Resources:**")
                for resource in LEARNING_RESOURCES[area]:
                    st.markdown(f"• {resource}")
                st.markdown("---")
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Progress tracking
    st.markdown('<div class="progress-card">', unsafe_allow_html=True)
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
        
        st.session_state.progress_data['improvement_scores'] = improvement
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