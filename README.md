# Malaysian Food Knowledge Quiz

A Python application for conducting a multiple-choice quiz about Malaysian food knowledge and origins, with statistical analysis capabilities.

## Features

- **Interactive GUI Quiz**: Built with tkinter for user-friendly interface
- **Two Question Types**:
  - Type A: Text-based questions
  - Type B: Questions with images
- **Statistical Analysis**: Comprehensive analysis using pandas, numpy, and matplotlib
- **Data Persistence**: Results saved to external files
- **Visualization**: Charts and graphs for data analysis

## Files Structure

```
├── main.py              # Main quiz application
├── result.py            # Statistical analysis program
├── question.txt         # Question bank (input file)
├── answers.txt          # Participant answers (output file)
├── requirements.txt     # Python dependencies
├── img/                 # Images for Type B questions
│   ├── question_3.jpg   # Image for question 3
│   └── question_4.jpg   # Image for question 4
└── README.md           # This file
```

## Installation

1. Install Python 3.7 or higher
2. Install required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Quiz

1. Run the main quiz application:
   ```bash
   python main.py
   ```

2. Enter participant name and start the quiz
3. Answer all 4 questions (2 Type A, 2 Type B)
4. Submit to view results
5. Repeat for at least 5 participants

### Analyzing Results

1. After collecting data from 5+ participants, run the analysis:
   ```bash
   python result.py
   ```

2. The program will generate:
   - Statistical summary (average, median, mean)
   - Individual participant results
   - Question-wise analysis
   - Data visualizations (saved as quiz_analysis.png)
   - Detailed CSV report (detailed_results.csv)

## Question Bank Format

The `question.txt` file uses the following format:
```
question_id:type:question:optionA:optionB:optionC:optionD:correct_answer
```

Example:
```
1:A:What is the main ingredient in Nasi Lemak?:Coconut rice:Plain rice:Basmati rice:Jasmine rice:A
```

## Statistical Analysis

The analysis includes:
- **Basic Statistics**: Average, median, mean, standard deviation
- **Individual Results**: Score for each participant
- **Question Analysis**: Performance by question type
- **Visualizations**: Histograms, bar charts, box plots
- **Correlation Analysis**: Relationship between question performance

## Sample Questions

### Type A (Text-based)
1. What is the main ingredient in Nasi Lemak?
2. Which state in Malaysia is famous for Penang Char Kway Teow?

### Type B (Image-based)
3. What is this traditional Malaysian dessert called? [Image]
4. This is a popular Malaysian street food. What is it called? [Image]

## Requirements

- Python 3.7+ (tkinter is included by default)
- Pillow (PIL) for image handling
- pandas for data analysis
- numpy for numerical computations
- matplotlib for visualizations

## Notes

- Ensure images for Type B questions are placed in the `img/` folder
- Image files should be named as `question_X.jpg` where X is the question ID
- The application supports multiple participants and saves all results
- Statistical analysis requires at least 5 participants for meaningful results
