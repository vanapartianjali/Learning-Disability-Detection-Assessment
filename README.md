# 🧠 Learning Disability Detection & Assessment System

A comprehensive web application for detecting learning disabilities and providing personalized assessment tests with improvement recommendations.

## 🌟 Features

### **Core Functionality**
- **Learning Disability Detection**: ML-powered initial assessment using Random Forest and Logistic Regression models
- **Difficulty Selection**: Choose between Easy, Medium, and Hard difficulty levels
- **Comprehensive Testing**: 5 different types of assessments
- **Performance Tracking**: Detailed scoring and progress analysis
- **Personalized Recommendations**: Improvement resources based on weak areas
- **Downloadable Reports**: Comprehensive performance reports in PDF format

### **Assessment Tests**
1. **🧮 Mathematical Test**: Problem-solving and calculations at different difficulty levels
2. **✍️ Writing Test**: Creative writing prompts with scoring based on content and structure
3. **📖 Reading Test**: Comprehension and analysis with multiple-choice questions
4. **🧠 Memory Test**: Word memorization and recall with timer functionality
5. **🎭 Scenario Test**: Critical thinking and decision-making scenarios

### **User Experience**
- **Child-Friendly Design**: Attractive UI with colors, gradients, and badges
- **Interactive Elements**: Progress bars, achievement badges, and dynamic content
- **Responsive Layout**: Works on different screen sizes
- **Multi-Page Navigation**: Easy navigation between different sections

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/learning-disability-detection.git
   cd learning-disability-detection
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv learning_env
   ```

3. **Activate the virtual environment**
   - **Windows:**
     ```bash
     learning_env\Scripts\activate
     ```
   - **macOS/Linux:**
     ```bash
     source learning_env/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

6. **Open your browser**
   Navigate to `http://localhost:8501`

## 📁 Project Structure

```
learning-disability-detection/
├── app.py                          # Main Streamlit application
├── train_model.py                  # Model training script
├── data_set.py                     # Dataset generation script
├── test_all_functions.py           # Comprehensive test suite
├── requirements.txt                 # Python dependencies
├── README.md                       # Project documentation
├── .gitignore                      # Git ignore file
├── .streamlit/
│   └── config.toml                # Streamlit configuration
├── random_forest.pkl              # Trained Random Forest model
├── logistic_regression.pkl        # Trained Logistic Regression model
└── Extended_StudentsPerformance.csv # Extended dataset
```

## 🎯 How It Works

### **1. Initial Assessment**
- User provides personal information (age, gender, current scores)
- Selects difficulty level (Easy/Medium/Hard)
- ML models analyze the data to detect learning disabilities
- Shows confidence levels and detailed analysis

### **2. Comprehensive Testing**
- If LD is detected, user proceeds to 5 different tests
- Each test adapts to the selected difficulty level
- Questions are AI-generated and different each time
- Real-time scoring and feedback

### **3. Results & Recommendations**
- Performance visualization with interactive charts
- Achievement badges based on performance
- Personalized improvement resources
- Downloadable comprehensive reports

### **4. Learning Resources**
- Difficulty-specific improvement recommendations
- Resources for Math, Reading, Writing, Memory, and Scenario skills
- Structured learning paths for continued improvement

## 🛠️ Technical Details

### **Machine Learning Models**
- **Random Forest Classifier**: Primary model for LD detection
- **Logistic Regression**: Secondary model for validation
- **Feature Engineering**: 7 features including synthetic scores
- **Data Preprocessing**: Handling class imbalance with RandomOverSampler

### **Technologies Used**
- **Frontend**: Streamlit (Python web framework)
- **ML**: scikit-learn, pandas, numpy
- **Visualization**: Plotly for interactive charts
- **Audio Processing**: SpeechRecognition for future features
- **Data Handling**: CSV, Pickle for model serialization

### **Key Features**
- **Session State Management**: Maintains user progress across pages
- **Caching**: Optimized model loading and question generation
- **Error Handling**: Comprehensive error handling and user feedback
- **Responsive Design**: Works on desktop and mobile devices

## 📊 Model Performance

The application uses trained models with the following characteristics:
- **Accuracy**: High accuracy in LD detection
- **Features**: 7 comprehensive features for analysis
- **Validation**: Cross-validated models for reliability
- **Scalability**: Handles various age ranges and difficulty levels

## 🎨 Design Features

### **Child-Friendly Interface**
- Colorful gradients and attractive visuals
- Achievement badges and progress indicators
- Interactive elements and animations
- Easy-to-understand navigation

### **Accessibility**
- Clear typography and contrast
- Intuitive user interface
- Responsive design for all devices
- Multi-language support ready

## 🔧 Customization

### **Adding New Tests**
1. Add test questions to the `generate_questions` function
2. Create corresponding test display function
3. Update the test selection logic
4. Add learning resources for the new test type

### **Modifying Difficulty Levels**
1. Update question pools in `generate_questions`
2. Adjust scoring algorithms
3. Update learning resources accordingly

### **Customizing UI**
1. Modify CSS in the `st.markdown` section
2. Update color schemes and styling
3. Add new interactive elements

## 🧪 Testing

Run the comprehensive test suite:
```bash
python test_all_functions.py
```

This will test:
- ✅ App structure and file integrity
- ✅ Data loading and model functionality
- ✅ Question generation for all test types
- ✅ Learning resources availability
- ✅ Prediction accuracy and reliability

## 📈 Future Enhancements

### **Planned Features**
- **Speech Recognition**: Audio input for reading tests
- **Advanced Analytics**: Detailed performance tracking over time
- **Multi-User Support**: User accounts and progress saving
- **Mobile App**: Native mobile application
- **AI Tutor**: Personalized learning recommendations

### **Technical Improvements**
- **Database Integration**: Persistent user data storage
- **API Development**: RESTful API for external integrations
- **Cloud Deployment**: AWS/Azure deployment options
- **Real-time Collaboration**: Multi-user testing sessions

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Streamlit**: For the amazing web framework
- **scikit-learn**: For the machine learning capabilities
- **Plotly**: For interactive visualizations
- **Open Source Community**: For inspiration and support

## 📞 Support

If you encounter any issues or have questions:
1. Check the [Issues](https://github.com/yourusername/learning-disability-detection/issues) page
2. Create a new issue with detailed description
3. Contact the development team

---

**Made with ❤️ for better learning outcomes** 