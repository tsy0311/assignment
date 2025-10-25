# Malaysian Food Knowledge Quiz - Project Summary

## Project Overview
A comprehensive Python application for conducting a multiple-choice quiz about Malaysian food knowledge and origins, with statistical analysis capabilities. The project fulfills all requirements for the F&B company's research programme.

## ✅ Completed Features

### Task 1 - Program Design
1. **Quiz Questions Design**:
   - 4 questions total (2 Type A text-based, 2 Type B image-based)
   - All questions focus on Malaysian food knowledge and origins
   - Questions properly formatted with A, B, C, D choices
   - Correct answers highlighted in the question bank

2. **GUI Prototype**:
   - Modern, user-friendly interface using tkinter
   - Participant name input
   - Question display with proper formatting
   - Clickable answer options (radio buttons)
   - Navigation buttons (Previous, Next, Submit)
   - Results page with score summary and detailed table

### Task 2 - Python Program Development
1. **Main Application (main.py)**:
   - ✅ Proper variable declarations with appropriate naming
   - ✅ User name input functionality
   - ✅ Question page with participant name, question numbering, clickable options
   - ✅ Image embedding for Type B questions
   - ✅ Submit, next, and previous buttons
   - ✅ Answer page with participant name, total score, summary table
   - ✅ Proper calculations for individual and total marks
   - ✅ Clean coding style with proper indentation and comments

2. **Statistical Analysis (result.py)**:
   - ✅ External library usage (matplotlib, numpy, pandas)
   - ✅ Average, median, and mean calculations
   - ✅ Data visualization with multiple chart types
   - ✅ Question-wise analysis
   - ✅ Individual participant results
   - ✅ CSV export functionality

## 📊 Sample Results (5 Participants)

| Participant | Score | Percentage |
|-------------|-------|------------|
| Ahmad Rahman | 2/4 | 50% |
| Siti Nurhaliza | 4/4 | 100% |
| Muhammad Ali | 4/4 | 100% |
| Priya Devi | 2/4 | 50% |
| Lim Wei Ming | 3/4 | 75% |

### Statistical Analysis Results:
- **Average Score**: 3.00
- **Median Score**: 3.00
- **Mean Score**: 3.00
- **Highest Score**: 4
- **Lowest Score**: 2
- **Standard Deviation**: 0.89

## 🗂️ File Structure

```
Assignment 2/
├── main.py                    # Main quiz application
├── result.py                  # Statistical analysis program
├── question.txt              # Question bank (input file)
├── answers.txt               # Participant answers (output file)
├── requirements.txt          # Python dependencies
├── demo.py                   # Demo application
├── test_quiz.py             # Test data generator
├── create_placeholders.py   # Image placeholder creator
├── img/                     # Images for Type B questions
│   ├── question_3.jpg       # Placeholder for question 3
│   └── question_4.jpg       # Placeholder for question 4
├── quiz_analysis.png        # Generated visualization
├── detailed_results.csv     # Detailed analysis results
├── README.md               # Documentation
└── PROJECT_SUMMARY.md      # This file
```

## 🎯 Question Bank Design

### Type A Questions (Text-based):
1. **Question**: What is the main ingredient in Nasi Lemak?
   - A. Coconut rice ✓
   - B. Plain rice
   - C. Basmati rice
   - D. Jasmine rice

2. **Question**: Which state in Malaysia is famous for Penang Char Kway Teow?
   - A. Penang ✓
   - B. Selangor
   - C. Johor
   - D. Perak

### Type B Questions (Image-based):
3. **Question**: What is this traditional Malaysian dessert called? [Image]
   - A. Kuih Lapis ✓
   - B. Kuih Seri Muka
   - C. Kuih Talam
   - D. Kuih Angku

4. **Question**: This is a popular Malaysian street food. What is it called? [Image]
   - A. Satay ✓
   - B. Rendang
   - C. Laksa
   - D. Curry Mee

## 🚀 How to Run

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Quiz**:
   ```bash
   python main.py
   ```

3. **Generate Sample Data** (optional):
   ```bash
   python test_quiz.py
   ```

4. **Run Statistical Analysis**:
   ```bash
   python result.py
   ```

5. **View Demo**:
   ```bash
   python demo.py
   ```

## 📈 Technical Implementation

### Key Features:
- **GUI Framework**: tkinter for cross-platform compatibility
- **Image Handling**: PIL/Pillow for Type B question images
- **Data Analysis**: pandas for data manipulation, numpy for calculations
- **Visualization**: matplotlib for charts and graphs
- **Data Persistence**: JSON format for results storage
- **Error Handling**: Comprehensive error handling throughout

### Code Quality:
- ✅ Proper variable naming conventions
- ✅ Appropriate data types usage
- ✅ Clean code structure with functions
- ✅ Comprehensive comments
- ✅ Error handling and validation
- ✅ Modular design for maintainability

## 🎨 GUI Screenshots

The application includes:
- **Welcome Screen**: Name input with start button
- **Question Pages**: Clean layout with question text, options, and navigation
- **Image Display**: Proper image handling for Type B questions
- **Results Page**: Comprehensive score summary with detailed breakdown
- **Navigation**: Intuitive previous/next/submit button system

## 📊 Statistical Analysis Features

1. **Basic Statistics**: Average, median, mean, standard deviation
2. **Individual Analysis**: Per-participant score breakdown
3. **Question Analysis**: Performance by question type and difficulty
4. **Visualizations**: 
   - Score distribution histogram
   - Individual participant bar chart
   - Question type comparison
   - Box plot for score distribution
5. **Data Export**: CSV format for further analysis

## ✅ Requirements Compliance

- ✅ 4 questions total (2 Type A, 2 Type B)
- ✅ 4 choices per question (A, B, C, D)
- ✅ External input file (question.txt)
- ✅ External output file (answers.txt)
- ✅ Minimum 5 participants support
- ✅ Participant identification (name)
- ✅ Statistical analysis (average, median, mean)
- ✅ External libraries (matplotlib, numpy, pandas)
- ✅ Proper question format with colon delimiter
- ✅ Image support for Type B questions

## 🎯 Project Success

The Malaysian Food Knowledge Quiz application successfully meets all requirements and provides a comprehensive solution for the F&B company's research programme. The system is ready for deployment and can handle multiple participants while providing detailed statistical analysis of Malaysian food knowledge and origins.
