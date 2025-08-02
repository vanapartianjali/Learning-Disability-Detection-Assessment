import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
import random
import json
import base64
from io import BytesIO
import pickle
import os

# Page configuration
st.set_page_config(
    page_title="Learning Disability Detection & Assessment",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for child-friendly design
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(90deg, #FF6B6B, #4ECDC4, #45B7D1, #96CEB4, #FFEAA7);
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 2rem;
    }
    .test-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        color: white;
    }
    .achievement-badge {
        display: inline-block;
        background: linear-gradient(45deg, #FFD700, #FFA500);
        color: white;
        padding: 0.5rem 1rem;
        border-radius: 25px;
        margin: 0.5rem;
        font-weight: bold;
    }
    .difficulty-easy { background: linear-gradient(45deg, #4CAF50, #45a049); }
    .difficulty-medium { background: linear-gradient(45deg, #FF9800, #F57C00); }
    .difficulty-hard { background: linear-gradient(45deg, #F44336, #D32F2F); }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'home'
if 'user_data' not in st.session_state:
    st.session_state.user_data = {}
if 'test_results' not in st.session_state:
    st.session_state.test_results = {}
if 'current_test' not in st.session_state:
    st.session_state.current_test = None
if 'test_questions' not in st.session_state:
    st.session_state.test_questions = {}
if 'user_answers' not in st.session_state:
    st.session_state.user_answers = {}

# Load models
@st.cache_resource
def load_models():
    try:
        with open('random_forest.pkl', 'rb') as f:
            rf_model = pickle.load(f)
        with open('logistic_regression.pkl', 'rb') as f:
            lr_model = pickle.load(f)
        return rf_model, lr_model
    except:
        st.error("Model files not found. Please run train_model.py first.")
        return None, None

# AI-generated questions for different difficulty levels
def generate_questions(difficulty, test_type=None):
    questions = {
        'mathematical': {
            'easy': [
                {'question': 'What is 5 + 3?', 'answer': '8', 'options': ['6', '7', '8', '9']},
                {'question': 'What is 10 - 4?', 'answer': '6', 'options': ['4', '5', '6', '7']},
                {'question': 'What is 2 × 3?', 'answer': '6', 'options': ['4', '5', '6', '8']},
                {'question': 'What is 8 ÷ 2?', 'answer': '4', 'options': ['2', '3', '4', '6']},
                {'question': 'What is 15 + 5?', 'answer': '20', 'options': ['18', '19', '20', '21']}
            ],
            'medium': [
                {'question': 'What is 25 × 4?', 'answer': '100', 'options': ['80', '90', '100', '110']},
                {'question': 'What is 72 ÷ 8?', 'answer': '9', 'options': ['7', '8', '9', '10']},
                {'question': 'What is 15 + 27?', 'answer': '42', 'options': ['40', '41', '42', '43']},
                {'question': 'What is 50 - 18?', 'answer': '32', 'options': ['30', '31', '32', '33']},
                {'question': 'What is 6 × 7?', 'answer': '42', 'options': ['40', '41', '42', '43']}
            ],
            'hard': [
                {'question': 'What is 125 × 8?', 'answer': '1000', 'options': ['800', '900', '1000', '1100']},
                {'question': 'What is 256 ÷ 16?', 'answer': '16', 'options': ['14', '15', '16', '17']},
                {'question': 'What is 89 + 156?', 'answer': '245', 'options': ['235', '240', '245', '250']},
                {'question': 'What is 500 - 127?', 'answer': '373', 'options': ['370', '372', '373', '375']},
                {'question': 'What is 23 × 12?', 'answer': '276', 'options': ['250', '260', '276', '280']}
            ]
        },
        'writing': {
            'easy': [
                {'question': 'Write a sentence about your favorite animal.', 'max_words': 10, 'keywords': ['animal', 'like', 'favorite']},
                {'question': 'Describe what you did yesterday in 2 sentences.', 'max_words': 15, 'keywords': ['yesterday', 'did', 'went']},
                {'question': 'Write about your best friend.', 'max_words': 12, 'keywords': ['friend', 'best', 'name']},
                {'question': 'Describe your favorite food.', 'max_words': 10, 'keywords': ['food', 'favorite', 'like']},
                {'question': 'Write about your school.', 'max_words': 12, 'keywords': ['school', 'class', 'teacher']}
            ],
            'medium': [
                {'question': 'Write a short story about a magical adventure (3-4 sentences).', 'max_words': 25, 'keywords': ['adventure', 'magical', 'story']},
                {'question': 'Describe your dream vacation destination.', 'max_words': 20, 'keywords': ['vacation', 'dream', 'destination']},
                {'question': 'Write about a time you helped someone.', 'max_words': 18, 'keywords': ['helped', 'someone', 'time']},
                {'question': 'Describe your favorite hobby and why you enjoy it.', 'max_words': 22, 'keywords': ['hobby', 'enjoy', 'favorite']},
                {'question': 'Write about your goals for the future.', 'max_words': 20, 'keywords': ['goals', 'future', 'want']}
            ],
            'hard': [
                {'question': 'Write a persuasive paragraph about why reading is important.', 'max_words': 35, 'keywords': ['reading', 'important', 'knowledge', 'learn']},
                {'question': 'Describe a challenging situation you faced and how you overcame it.', 'max_words': 30, 'keywords': ['challenging', 'situation', 'overcame', 'faced']},
                {'question': 'Write about the impact of technology on education.', 'max_words': 32, 'keywords': ['technology', 'education', 'impact', 'learning']},
                {'question': 'Describe your ideal learning environment.', 'max_words': 28, 'keywords': ['learning', 'environment', 'ideal', 'study']},
                {'question': 'Write about the importance of teamwork.', 'max_words': 30, 'keywords': ['teamwork', 'important', 'together', 'collaboration']}
            ]
        },
        'reading': {
            'easy': [
                {'text': 'The cat sat on the mat.', 'questions': [
                    {'question': 'What sat on the mat?', 'answer': 'cat', 'options': ['dog', 'cat', 'bird', 'fish']},
                    {'question': 'Where did the cat sit?', 'answer': 'mat', 'options': ['chair', 'table', 'mat', 'bed']}
                ]},
                {'text': 'I like to eat apples.', 'questions': [
                    {'question': 'What does the person like to eat?', 'answer': 'apples', 'options': ['bananas', 'oranges', 'apples', 'grapes']},
                    {'question': 'What is the person talking about?', 'answer': 'food', 'options': ['food', 'animals', 'colors', 'numbers']}
                ]},
                {'text': 'The sun is bright today.', 'questions': [
                    {'question': 'What is bright today?', 'answer': 'sun', 'options': ['moon', 'stars', 'sun', 'clouds']},
                    {'question': 'How is the sun today?', 'answer': 'bright', 'options': ['dark', 'bright', 'cold', 'hot']}
                ]}
            ],
            'medium': [
                {'text': 'The little girl walked to the park with her dog. She played on the swings and slides. Her dog ran around and chased birds.', 'questions': [
                    {'question': 'Who walked to the park?', 'answer': 'little girl', 'options': ['boy', 'little girl', 'man', 'woman']},
                    {'question': 'What did she play on?', 'answer': 'swings and slides', 'options': ['swings and slides', 'trees', 'grass', 'flowers']},
                    {'question': 'What did the dog do?', 'answer': 'chased birds', 'options': ['slept', 'ate', 'chased birds', 'sat']}
                ]},
                {'text': 'Tom loves to read books. He visits the library every week. His favorite books are about space and planets.', 'questions': [
                    {'question': 'What does Tom love to do?', 'answer': 'read books', 'options': ['play games', 'read books', 'watch TV', 'draw']},
                    {'question': 'How often does he visit the library?', 'answer': 'every week', 'options': ['every day', 'every week', 'every month', 'never']},
                    {'question': 'What are his favorite books about?', 'answer': 'space and planets', 'options': ['animals', 'space and planets', 'cars', 'food']}
                ]}
            ],
            'hard': [
                {'text': 'The ancient castle stood majestically on the hilltop, its stone walls weathered by centuries of wind and rain. Inside, the grand hall echoed with the footsteps of visitors who came to admire the beautiful architecture and learn about the rich history of the royal family who once lived there.', 'questions': [
                    {'question': 'Where was the castle located?', 'answer': 'hilltop', 'options': ['valley', 'hilltop', 'forest', 'beach']},
                    {'question': 'What affected the castle walls?', 'answer': 'wind and rain', 'options': ['snow', 'wind and rain', 'sun', 'fire']},
                    {'question': 'What did visitors come to do?', 'answer': 'admire architecture and learn history', 'options': ['sleep', 'eat', 'admire architecture and learn history', 'work']}
                ]}
            ]
        },
        'memory': {
            'easy': [
                {'words': ['cat', 'dog', 'bird', 'fish', 'rabbit'], 'time': 10},
                {'words': ['red', 'blue', 'green', 'yellow', 'purple'], 'time': 10},
                {'words': ['apple', 'banana', 'orange', 'grape', 'pear'], 'time': 10}
            ],
            'medium': [
                {'words': ['computer', 'telephone', 'television', 'camera', 'radio', 'laptop'], 'time': 12},
                {'words': ['mountain', 'ocean', 'forest', 'desert', 'river', 'lake'], 'time': 12},
                {'words': ['doctor', 'teacher', 'engineer', 'artist', 'chef', 'pilot'], 'time': 12}
            ],
            'hard': [
                {'words': ['democracy', 'philosophy', 'technology', 'environment', 'education', 'innovation', 'culture'], 'time': 15},
                {'words': ['sustainability', 'biodiversity', 'conservation', 'renewable', 'ecosystem', 'climate', 'preservation'], 'time': 15},
                {'words': ['entrepreneurship', 'collaboration', 'communication', 'leadership', 'creativity', 'adaptability', 'resilience'], 'time': 15}
            ]
        },
        'scenario': {
            'easy': [
                {'scenario': 'You find a lost puppy on your way home. What would you do?', 'keywords': ['help', 'puppy', 'lost', 'care']},
                {'scenario': 'Your friend is sad because they failed a test. How would you help them?', 'keywords': ['comfort', 'friend', 'sad', 'help']},
                {'scenario': 'You see someone drop their wallet. What should you do?', 'keywords': ['return', 'wallet', 'honest', 'help']}
            ],
            'medium': [
                {'scenario': 'You notice your classmate is being bullied. How would you handle this situation?', 'keywords': ['bullying', 'help', 'report', 'support']},
                {'scenario': 'You accidentally break something valuable at a friend\'s house. What would you do?', 'keywords': ['apologize', 'responsible', 'honest', 'fix']},
                {'scenario': 'You see someone cheating on a test. How would you respond?', 'keywords': ['cheating', 'report', 'honest', 'fair']}
            ],
            'hard': [
                {'scenario': 'You discover that your company\'s new product has a safety issue. How would you address this ethical dilemma?', 'keywords': ['ethics', 'safety', 'responsibility', 'action']},
                {'scenario': 'You witness discrimination in your workplace. What steps would you take to address this?', 'keywords': ['discrimination', 'equality', 'action', 'justice']},
                {'scenario': 'You find evidence that could help solve a crime, but sharing it might put you at risk. How would you handle this?', 'keywords': ['justice', 'safety', 'responsibility', 'courage']}
            ]
        }
    }
    
    if test_type:
        # Return questions for specific test type and difficulty
        return questions[test_type][difficulty]
    else:
        # Return all questions for the difficulty level
        return {test_type: questions[test_type][difficulty] for test_type in questions.keys()}

# Learning resources for improvement
LEARNING_RESOURCES = {
    'mathematical': {
        'easy': [
            'Practice basic addition and subtraction with flashcards',
            'Use counting objects to understand numbers',
            'Play number games and puzzles',
            'Practice telling time and counting money'
        ],
        'medium': [
            'Practice multiplication tables daily',
            'Solve word problems step by step',
            'Use visual aids like number lines',
            'Practice mental math strategies'
        ],
        'hard': [
            'Practice advanced problem-solving techniques',
            'Work on algebra and geometry concepts',
            'Use online math practice platforms',
            'Solve real-world math problems'
        ]
    },
    'writing': {
        'easy': [
            'Practice writing simple sentences daily',
            'Use picture prompts for writing',
            'Practice spelling common words',
            'Read more to improve vocabulary'
        ],
        'medium': [
            'Practice writing paragraphs with topic sentences',
            'Use graphic organizers for writing',
            'Practice different types of writing (narrative, descriptive)',
            'Work on grammar and punctuation'
        ],
        'hard': [
            'Practice essay writing with proper structure',
            'Work on advanced grammar and style',
            'Practice persuasive and argumentative writing',
            'Develop critical thinking in writing'
        ]
    },
    'reading': {
        'easy': [
            'Practice phonics and letter sounds',
            'Read simple books with pictures',
            'Practice sight words daily',
            'Use reading apps and games'
        ],
        'medium': [
            'Practice reading comprehension strategies',
            'Read books at your level daily',
            'Practice summarizing what you read',
            'Work on reading fluency'
        ],
        'hard': [
            'Practice advanced reading comprehension',
            'Read diverse materials and genres',
            'Practice critical reading and analysis',
            'Work on reading speed and efficiency'
        ]
    },
    'memory': {
        'easy': [
            'Practice memory games and puzzles',
            'Use mnemonic devices for remembering',
            'Practice chunking information',
            'Use visual aids for memory'
        ],
        'medium': [
            'Practice active recall techniques',
            'Use spaced repetition methods',
            'Practice memory palace technique',
            'Work on concentration exercises'
        ],
        'hard': [
            'Practice advanced memory techniques',
            'Use cognitive training exercises',
            'Practice mindfulness and focus',
            'Work on memory strategies for complex information'
        ]
    },
    'scenario': {
        'easy': [
            'Practice identifying emotions in situations',
            'Role-play different scenarios',
            'Discuss problem-solving strategies',
            'Practice empathy and understanding others'
        ],
        'medium': [
            'Practice critical thinking exercises',
            'Work on decision-making frameworks',
            'Practice analyzing different perspectives',
            'Develop problem-solving strategies'
        ],
        'hard': [
            'Practice ethical decision-making',
            'Work on complex problem analysis',
            'Practice systems thinking',
            'Develop strategic thinking skills'
        ]
    }
}

def home_page():
    st.markdown("""
    <div class="main-header">
        <h1>🧠 Learning Disability Detection & Assessment</h1>
        <h3>Comprehensive Testing and Improvement System</h3>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        ### Welcome to Your Learning Journey! 🌟
        
        This app helps identify learning challenges and provides personalized support to improve your skills.
        
        **What we'll do:**
        - 📊 Assess your current abilities
        - 🧪 Conduct comprehensive tests
        - 📈 Track your progress
        - 🎯 Provide personalized improvement plans
        - 📋 Generate detailed reports
        
        Ready to begin your assessment?
        """)
        
        if st.button("🚀 Start Assessment", use_container_width=True):
            st.session_state.current_page = 'detection'
            st.rerun()

def detection_page():
    st.markdown("""
    <div class="main-header">
        <h1>🔍 Initial Assessment</h1>
        <h3>Let's understand your learning profile</h3>
    </div>
    """, unsafe_allow_html=True)
    
    with st.form("detection_form"):
        st.subheader("📋 Personal Information")
        
        col1, col2 = st.columns(2)
        
        with col1:
            age = st.number_input("Age", min_value=5, max_value=100, value=18)
            gender = st.selectbox("Gender", ["Male", "Female", "Other"])
        
        with col2:
            difficulty = st.selectbox("Choose Difficulty Level", ["easy", "medium", "hard"])
            st.info(f"Selected difficulty: **{difficulty.upper()}** level")
        
        st.subheader("📊 Current Performance Scores")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            math_score = st.slider("Mathematics Score", 0, 100, 70)
            st.metric("Math Score", f"{math_score}/100")
        
        with col2:
            reading_score = st.slider("Reading Score", 0, 100, 75)
            st.metric("Reading Score", f"{reading_score}/100")
        
        with col3:
            writing_score = st.slider("Writing Score", 0, 100, 72)
            st.metric("Writing Score", f"{writing_score}/100")
        
        submitted = st.form_submit_button("🔍 Analyze Learning Profile")
        
        if submitted:
            # Load models and make prediction
            rf_model, lr_model = load_models()
            
            if rf_model is not None:
                # Create feature array for prediction with all 7 features
                # Features: [age, gender, math_score, reading_score, writing_score, memory_score, scenario_score]
                # Generate synthetic memory_score and scenario_score based on other scores
                memory_score = (math_score + reading_score) // 2 + random.randint(-10, 10)
                memory_score = max(0, min(100, memory_score))  # Clamp between 0-100
                
                scenario_score = (reading_score + writing_score) // 2 + random.randint(-10, 10)
                scenario_score = max(0, min(100, scenario_score))  # Clamp between 0-100
                
                features = np.array([[
                    age, 
                    1 if gender == "Male" else 0, 
                    math_score, 
                    reading_score, 
                    writing_score,
                    memory_score,
                    scenario_score
                ]])
                
                # Make prediction
                prediction = rf_model.predict(features)[0]
                confidence = max(rf_model.predict_proba(features)[0])
                
                # Store user data
                st.session_state.user_data = {
                    'age': age,
                    'gender': gender,
                    'math_score': math_score,
                    'reading_score': reading_score,
                    'writing_score': writing_score,
                    'memory_score': memory_score,
                    'scenario_score': scenario_score,
                    'difficulty': difficulty,
                    'prediction': prediction,
                    'confidence': confidence
                }
                
                st.session_state.current_page = 'results'
                st.rerun()
            else:
                st.error("Models not available. Please ensure model files are present.")

def results_page():
    user_data = st.session_state.user_data
    
    st.markdown("""
    <div class="main-header">
        <h1>📊 Assessment Results</h1>
        <h3>Your Learning Profile Analysis</h3>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("🔍 Analysis Results")
        
        if user_data['prediction'] == 1:
            st.error("⚠️ Learning Disability Detected")
            st.markdown("""
            Based on your assessment scores, we've identified potential learning challenges.
            **Don't worry!** This is just the first step in your improvement journey.
            """)
            
            # Show confidence
            confidence_color = "red" if user_data['confidence'] < 0.7 else "orange"
            st.markdown(f"""
            <div style="background: {confidence_color}; padding: 1rem; border-radius: 10px; color: white;">
                <strong>Detection Confidence: {user_data['confidence']:.1%}</strong>
            </div>
            """, unsafe_allow_html=True)
            
            st.info("🎯 **Next Steps:** Complete our comprehensive tests to get personalized improvement recommendations.")
            
            if st.button("🧪 Start Comprehensive Tests", use_container_width=True):
                st.session_state.current_page = 'tests'
                st.rerun()
                
        else:
            st.success("✅ No Learning Disability Detected")
            st.markdown("""
            Great news! Your assessment shows typical learning patterns.
            However, you can still take our tests to identify areas for improvement.
            """)
            
            st.markdown(f"""
            <div style="background: green; padding: 1rem; border-radius: 10px; color: white;">
                <strong>Detection Confidence: {user_data['confidence']:.1%}</strong>
            </div>
            """, unsafe_allow_html=True)
            
            if st.button("🧪 Take Tests Anyway", use_container_width=True):
                st.session_state.current_page = 'tests'
                st.rerun()
    
    with col2:
        st.subheader("📈 Your Scores")
        
        # Create radar chart
        fig = go.Figure()
        
        fig.add_trace(go.Scatterpolar(
            r=[user_data['math_score'], user_data['reading_score'], user_data['writing_score']],
            theta=['Math', 'Reading', 'Writing'],
            fill='toself',
            name='Your Scores'
        ))
        
        fig.update_layout(
            polar=dict(
                radialaxis=dict(
                    visible=True,
                    range=[0, 100]
                )),
            showlegend=False,
            title="Performance Overview"
        )
        
        st.plotly_chart(fig, use_container_width=True)

def tests_page():
    st.markdown("""
    <div class="main-header">
        <h1>🧪 Comprehensive Assessment Tests</h1>
        <h3>Let's evaluate your skills in detail</h3>
    </div>
    """, unsafe_allow_html=True)
    
    user_data = st.session_state.user_data
    difficulty = user_data['difficulty']
    
    # Initialize test results if not exists
    if 'test_results' not in st.session_state:
        st.session_state.test_results = {}
    
    # Test selection
    test_options = ["Mathematical Test", "Writing Test", "Reading Test", "Memory Test", "Scenario Test"]
    
    if 'current_test' not in st.session_state:
        st.session_state.current_test = None
    
    if st.session_state.current_test is None:
        st.subheader("🎯 Select a Test")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            **Available Tests:**
            - 🧮 **Mathematical Test**: Problem-solving and calculations
            - ✍️ **Writing Test**: Creative and structured writing
            - 📖 **Reading Test**: Comprehension and analysis
            - 🧠 **Memory Test**: Recall and retention
            - 🎭 **Scenario Test**: Critical thinking and decision-making
            """)
        
        with col2:
            st.info(f"**Difficulty Level:** {difficulty.upper()}")
            st.info(f"**Age:** {user_data['age']} years")
        
        # Test buttons
        cols = st.columns(5)
        for i, test in enumerate(test_options):
            with cols[i]:
                if st.button(f"🧪 {test.split()[0]}", use_container_width=True):
                    st.session_state.current_test = test
                    st.rerun()
    
    else:
        # Display current test
        display_current_test()

def display_current_test():
    test_name = st.session_state.current_test
    user_data = st.session_state.user_data
    difficulty = user_data['difficulty']
    
    st.subheader(f"🧪 {test_name}")
    
    # Back button
    if st.button("← Back to Test Selection"):
        st.session_state.current_test = None
        st.rerun()
    
    # Generate questions if not already done
    if test_name not in st.session_state.test_questions:
        # Map test name to test type
        test_type_map = {
            "Mathematical Test": "mathematical",
            "Writing Test": "writing", 
            "Reading Test": "reading",
            "Memory Test": "memory",
            "Scenario Test": "scenario"
        }
        test_type = test_type_map.get(test_name)
        questions = generate_questions(difficulty, test_type)
        st.session_state.test_questions[test_name] = questions
    
    questions = st.session_state.test_questions[test_name]
    
    if test_name == "Mathematical Test":
        display_math_test(questions)
    elif test_name == "Writing Test":
        display_writing_test(questions)
    elif test_name == "Reading Test":
        display_reading_test(questions)
    elif test_name == "Memory Test":
        display_memory_test(questions)
    elif test_name == "Scenario Test":
        display_scenario_test(questions)

def display_math_test(questions):
    st.markdown("""
    <div class="test-card">
        <h3>🧮 Mathematical Test</h3>
        <p>Solve the following mathematical problems. Choose the correct answer from the options provided.</p>
    </div>
    """, unsafe_allow_html=True)
    
    if 'math_answers' not in st.session_state:
        st.session_state.math_answers = {}
    
    for i, q in enumerate(questions):
        st.markdown(f"**Question {i+1}:** {q['question']}")
        
        answer = st.radio(
            f"Select your answer:",
            q['options'],
            key=f"math_q_{i}",
            label_visibility="collapsed"
        )
        
        st.session_state.math_answers[i] = answer
    
    if st.button("✅ Submit Math Test"):
        # Calculate score
        correct = 0
        for i, q in enumerate(questions):
            if st.session_state.math_answers[i] == q['answer']:
                correct += 1
        
        score = (correct / len(questions)) * 100
        st.session_state.test_results['mathematical'] = score
        
        st.success(f"🎉 Math Test Completed! Score: {score:.1f}%")
        st.session_state.current_test = None
        st.rerun()

def display_writing_test(questions):
    st.markdown("""
    <div class="test-card">
        <h3>✍️ Writing Test</h3>
        <p>Write thoughtful responses to the following prompts. Focus on clarity, creativity, and proper structure.</p>
    </div>
    """, unsafe_allow_html=True)
    
    if 'writing_answers' not in st.session_state:
        st.session_state.writing_answers = {}
    
    for i, q in enumerate(questions):
        st.markdown(f"**Prompt {i+1}:** {q['question']}")
        st.markdown(f"*Target length: {q['max_words']} words*")
        
        answer = st.text_area(
            f"Your response:",
            key=f"writing_q_{i}",
            height=150,
            placeholder="Write your response here..."
        )
        
        st.session_state.writing_answers[i] = answer
    
    if st.button("✅ Submit Writing Test"):
        # Calculate score based on length and keyword presence
        total_score = 0
        for i, q in enumerate(questions):
            answer = st.session_state.writing_answers[i]
            word_count = len(answer.split())
            
            # Score based on word count (50% of score)
            word_score = min(50, (word_count / q['max_words']) * 50)
            
            # Score based on keyword presence (50% of score)
            keyword_score = 0
            for keyword in q['keywords']:
                if keyword.lower() in answer.lower():
                    keyword_score += 50 / len(q['keywords'])
            
            question_score = (word_score + keyword_score) / 2
            total_score += question_score
        
        final_score = total_score / len(questions)
        st.session_state.test_results['writing'] = final_score
        
        st.success(f"🎉 Writing Test Completed! Score: {final_score:.1f}%")
        st.session_state.current_test = None
        st.rerun()

def display_reading_test(questions):
    st.markdown("""
    <div class="test-card">
        <h3>📖 Reading Test</h3>
        <p>Read the following passages carefully and answer the questions that follow.</p>
    </div>
    """, unsafe_allow_html=True)
    
    if 'reading_answers' not in st.session_state:
        st.session_state.reading_answers = {}
    
    question_counter = 0
    
    for passage_idx, passage in enumerate(questions):
        st.markdown(f"**Passage {passage_idx + 1}:**")
        st.info(passage['text'])
        
        for q_idx, q in enumerate(passage['questions']):
            st.markdown(f"**Question {question_counter + 1}:** {q['question']}")
            
            answer = st.radio(
                f"Select your answer:",
                q['options'],
                key=f"reading_q_{question_counter}",
                label_visibility="collapsed"
            )
            
            st.session_state.reading_answers[question_counter] = answer
            question_counter += 1
    
    if st.button("✅ Submit Reading Test"):
        # Calculate score
        correct = 0
        total_questions = sum(len(passage['questions']) for passage in questions)
        
        for i in range(total_questions):
            # Find the correct answer
            question_counter = 0
            for passage in questions:
                for q in passage['questions']:
                    if question_counter == i:
                        if st.session_state.reading_answers[i] == q['answer']:
                            correct += 1
                        break
                    question_counter += 1
        
        score = (correct / total_questions) * 100
        st.session_state.test_results['reading'] = score
        
        st.success(f"🎉 Reading Test Completed! Score: {score:.1f}%")
        st.session_state.current_test = None
        st.rerun()

def display_memory_test(questions):
    st.markdown("""
    <div class="test-card">
        <h3>🧠 Memory Test</h3>
        <p>You will see a list of words. Memorize them, then recall as many as you can.</p>
    </div>
    """, unsafe_allow_html=True)
    
    if 'memory_phase' not in st.session_state:
        st.session_state.memory_phase = 'show'
    
    if st.session_state.memory_phase == 'show':
        # Show words to memorize
        current_question = random.choice(questions)
        st.session_state.current_memory_words = current_question['words']
        st.session_state.memory_time = current_question['time']
        
        st.markdown(f"**Memorize these words for {current_question['time']} seconds:**")
        
        # Display words in a nice format
        words_display = " | ".join(current_question['words'])
        st.markdown(f"""
        <div style="background: #f0f0f0; padding: 2rem; border-radius: 10px; text-align: center; font-size: 1.5rem; font-weight: bold;">
            {words_display}
        </div>
        """, unsafe_allow_html=True)
        
        if st.button("⏰ Start Timer"):
            st.session_state.memory_phase = 'timer'
            st.rerun()
    
    elif st.session_state.memory_phase == 'timer':
        # Timer phase
        if 'timer_start' not in st.session_state:
            st.session_state.timer_start = datetime.now()
        
        elapsed = (datetime.now() - st.session_state.timer_start).seconds
        
        if elapsed < st.session_state.memory_time:
            remaining = st.session_state.memory_time - elapsed
            st.markdown(f"⏰ **Time remaining: {remaining} seconds**")
            
            # Show progress bar
            progress = elapsed / st.session_state.memory_time
            st.progress(progress)
            
            st.rerun()
        else:
            st.session_state.memory_phase = 'recall'
            st.rerun()
    
    elif st.session_state.memory_phase == 'recall':
        # Recall phase
        st.markdown("**Now write down as many words as you can remember:**")
        
        if 'memory_recall' not in st.session_state:
            st.session_state.memory_recall = ""
        
        recall = st.text_area(
            "Enter the words you remember (separated by commas):",
            value=st.session_state.memory_recall,
            key="memory_recall_input"
        )
        
        st.session_state.memory_recall = recall
        
        if st.button("✅ Submit Memory Test"):
            # Calculate score
            recalled_words = [word.strip().lower() for word in recall.split(',') if word.strip()]
            correct_words = [word.lower() for word in st.session_state.current_memory_words]
            
            correct = 0
            for word in recalled_words:
                if word in correct_words:
                    correct += 1
            
            score = (correct / len(correct_words)) * 100
            st.session_state.test_results['memory'] = score
            
            st.success(f"🎉 Memory Test Completed! Score: {score:.1f}%")
            st.session_state.current_test = None
            st.session_state.memory_phase = 'show'
            st.rerun()

def display_scenario_test(questions):
    st.markdown("""
    <div class="test-card">
        <h3>🎭 Scenario Test</h3>
        <p>Read each scenario and provide thoughtful responses about how you would handle the situation.</p>
    </div>
    """, unsafe_allow_html=True)
    
    if 'scenario_answers' not in st.session_state:
        st.session_state.scenario_answers = {}
    
    for i, q in enumerate(questions):
        st.markdown(f"**Scenario {i+1}:** {q['scenario']}")
        
        answer = st.text_area(
            f"Your response:",
            key=f"scenario_q_{i}",
            height=150,
            placeholder="Describe how you would handle this situation..."
        )
        
        st.session_state.scenario_answers[i] = answer
    
    if st.button("✅ Submit Scenario Test"):
        # Calculate score based on keyword presence and response length
        total_score = 0
        for i, q in enumerate(questions):
            answer = st.session_state.scenario_answers[i]
            word_count = len(answer.split())
            
            # Score based on response length (30% of score)
            length_score = min(30, (word_count / 50) * 30)  # Target 50 words
            
            # Score based on keyword presence (70% of score)
            keyword_score = 0
            for keyword in q['keywords']:
                if keyword.lower() in answer.lower():
                    keyword_score += 70 / len(q['keywords'])
            
            question_score = length_score + keyword_score
            total_score += question_score
        
        final_score = total_score / len(questions)
        st.session_state.test_results['scenario'] = final_score
        
        st.success(f"🎉 Scenario Test Completed! Score: {final_score:.1f}%")
        st.session_state.current_test = None
        st.rerun()

def final_results_page():
    st.markdown("""
    <div class="main-header">
        <h1>📊 Final Assessment Results</h1>
        <h3>Your Comprehensive Performance Report</h3>
    </div>
    """, unsafe_allow_html=True)
    
    user_data = st.session_state.user_data
    test_results = st.session_state.test_results
    
    # Calculate overall score
    if test_results:
        overall_score = sum(test_results.values()) / len(test_results)
    else:
        overall_score = 0
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📈 Test Performance")
        
        if test_results:
            # Create bar chart
            test_names = list(test_results.keys())
            scores = list(test_results.values())
            
            fig = px.bar(
                x=test_names,
                y=scores,
                title="Test Scores",
                labels={'x': 'Test Type', 'y': 'Score (%)'},
                color=scores,
                color_continuous_scale='RdYlGn'
            )
            
            fig.update_layout(
                yaxis_range=[0, 100],
                showlegend=False
            )
            
            st.plotly_chart(fig, use_container_width=True)
            
            # Overall score
            st.metric("Overall Performance", f"{overall_score:.1f}%")
            
            # Identify weak areas
            weak_areas = [test for test, score in test_results.items() if score < 70]
            
            if weak_areas:
                st.warning("⚠️ Areas for Improvement:")
                for area in weak_areas:
                    st.markdown(f"• **{area.title()}** ({test_results[area]:.1f}%)")
        
        else:
            st.info("No test results available yet.")
    
    with col2:
        st.subheader("🏆 Achievements")
        
        if test_results:
            achievements = []
            
            if overall_score >= 90:
                achievements.append("🌟 Master Learner")
            elif overall_score >= 80:
                achievements.append("🎯 Excellent Performance")
            elif overall_score >= 70:
                achievements.append("✅ Good Progress")
            else:
                achievements.append("📚 Learning in Progress")
            
            for test, score in test_results.items():
                if score >= 90:
                    achievements.append(f"🏅 {test.title()} Expert")
                elif score >= 80:
                    achievements.append(f"🥇 {test.title()} Advanced")
                elif score >= 70:
                    achievements.append(f"🥈 {test.title()} Intermediate")
                else:
                    achievements.append(f"📖 {test.title()} Beginner")
            
            for achievement in achievements:
                st.markdown(f'<div class="achievement-badge">{achievement}</div>', unsafe_allow_html=True)
    
    # Improvement recommendations
    if test_results and any(score < 70 for score in test_results.values()):
        st.subheader("📚 Improvement Recommendations")
        
        difficulty = user_data['difficulty']
        weak_areas = [test for test, score in test_results.items() if score < 70]
        
        for area in weak_areas:
            if area in LEARNING_RESOURCES:
                st.markdown(f"**{area.title()} Resources ({difficulty.title()} Level):**")
                for resource in LEARNING_RESOURCES[area][difficulty]:
                    st.markdown(f"• {resource}")
                st.markdown("---")
    
    # Download report
    if test_results:
        st.subheader("📋 Download Report")
        
        if st.button("📥 Download Performance Report"):
            generate_and_download_report(user_data, test_results, overall_score)

def generate_and_download_report(user_data, test_results, overall_score):
    # Create report content
    report_content = f"""
    LEARNING DISABILITY DETECTION & ASSESSMENT REPORT
    ================================================
    
    Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    
    PERSONAL INFORMATION
    --------------------
    Age: {user_data['age']}
    Gender: {user_data['gender']}
    Difficulty Level: {user_data['difficulty'].upper()}
    
    INITIAL ASSESSMENT
    ------------------
    Math Score: {user_data['math_score']}/100
    Reading Score: {user_data['reading_score']}/100
    Writing Score: {user_data['writing_score']}/100
    LD Detection: {'Yes' if user_data['prediction'] == 1 else 'No'}
    Confidence: {user_data['confidence']:.1%}
    
    COMPREHENSIVE TEST RESULTS
    --------------------------
    """
    
    for test, score in test_results.items():
        report_content += f"{test.title()}: {score:.1f}%\n"
    
    report_content += f"""
    Overall Performance: {overall_score:.1f}%
    
    RECOMMENDATIONS
    ---------------
    """
    
    weak_areas = [test for test, score in test_results.items() if score < 70]
    if weak_areas:
        report_content += "Areas for Improvement:\n"
        for area in weak_areas:
            report_content += f"- {area.title()}\n"
    else:
        report_content += "Excellent performance across all areas!\n"
    
    # Create download link
    b64 = base64.b64encode(report_content.encode()).decode()
    href = f'<a href="data:file/txt;base64,{b64}" download="learning_assessment_report.txt">📥 Download Report</a>'
    st.markdown(href, unsafe_allow_html=True)

# Main app logic
def main():
    # Sidebar navigation
    st.sidebar.title("🧠 Navigation")
    
    if st.sidebar.button("🏠 Home"):
        st.session_state.current_page = 'home'
        st.rerun()
    
    if st.sidebar.button("🔍 Assessment"):
        st.session_state.current_page = 'detection'
        st.rerun()
    
    if st.sidebar.button("🧪 Tests"):
        st.session_state.current_page = 'tests'
        st.rerun()
    
    if st.sidebar.button("📊 Results"):
        st.session_state.current_page = 'results'
        st.rerun()
    
    # Display current page
    if st.session_state.current_page == 'home':
        home_page()
    elif st.session_state.current_page == 'detection':
        detection_page()
    elif st.session_state.current_page == 'results':
        results_page()
    elif st.session_state.current_page == 'tests':
        tests_page()
    elif st.session_state.current_page == 'final_results':
        final_results_page()
    
    # Check if all tests are completed
    if st.session_state.current_page == 'tests' and len(st.session_state.test_results) == 5:
        st.session_state.current_page = 'final_results'
        st.rerun()

if __name__ == "__main__":
    main() 