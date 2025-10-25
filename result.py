import json
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
import os

class QuizAnalyzer:
    def __init__(self):
        self.results = []
        self.questions = []
        self.load_data()
    
    def load_data(self):
        """Load quiz results and questions from files"""
        try:
            # Load results
            if os.path.exists('answers.txt'):
                with open('answers.txt', 'r', encoding='utf-8') as file:
                    self.results = json.load(file)
            
            # Load questions
            if os.path.exists('question.txt'):
                with open('question.txt', 'r', encoding='utf-8') as file:
                    lines = file.readlines()
                    for line in lines:
                        parts = line.strip().split(':')
                        if len(parts) >= 6:
                            question_data = {
                                'id': parts[0],
                                'type': parts[1],
                                'question': parts[2],
                                'options': [parts[3], parts[4], parts[5], parts[6]],
                                'correct': parts[7] if len(parts) > 7 else 'A'
                            }
                            self.questions.append(question_data)
        except Exception as e:
            print(f"Error loading data: {e}")
    
    def basic_statistics(self):
        """Calculate basic statistics for all participants"""
        if not self.results:
            print("No results found!")
            return
        
        scores = [result['score'] for result in self.results]
        
        print("=" * 60)
        print("MALAYSIAN FOOD QUIZ - STATISTICAL ANALYSIS")
        print("=" * 60)
        print(f"Total Participants: {len(self.results)}")
        print(f"Total Questions: {len(self.questions)}")
        print()
        
        # Individual participant results
        print("INDIVIDUAL PARTICIPANT RESULTS:")
        print("-" * 40)
        for i, result in enumerate(self.results, 1):
            print(f"{i}. {result['participant_name']}: {result['score']}/{result['total_questions']}")
        print()
        
        # Statistical measures
        print("STATISTICAL ANALYSIS:")
        print("-" * 40)
        print(f"Highest Score: {max(scores)}")
        print(f"Lowest Score: {min(scores)}")
        print(f"Average Score: {np.mean(scores):.2f}")
        print(f"Median Score: {np.median(scores):.2f}")
        print(f"Mean Score: {np.mean(scores):.2f}")
        print(f"Standard Deviation: {np.std(scores):.2f}")
        print()
        
        # Question-wise analysis
        self.question_analysis()
        
        # Create visualizations
        self.create_visualizations(scores)
    
    def question_analysis(self):
        """Analyze performance by question"""
        print("QUESTION-WISE ANALYSIS:")
        print("-" * 40)
        
        for i, question in enumerate(self.questions):
            correct_count = 0
            total_attempts = len(self.results)
            
            for result in self.results:
                if (i < len(result['answers']) and 
                    result['answers'][i] == question['correct']):
                    correct_count += 1
            
            accuracy = (correct_count / total_attempts) * 100 if total_attempts > 0 else 0
            
            print(f"Question {i+1} ({question['type']}): {accuracy:.1f}% correct ({correct_count}/{total_attempts})")
            print(f"  Question: {question['question']}")
            print(f"  Correct Answer: {question['correct']}")
            print()
    
    def create_visualizations(self, scores):
        """Create data visualizations"""
        if not scores:
            return
        
        # Set up the plotting style
        plt.style.use('default')
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Malaysian Food Quiz - Statistical Analysis', fontsize=16, fontweight='bold')
        
        # 1. Score Distribution Histogram
        ax1.hist(scores, bins=range(min(scores), max(scores) + 2), alpha=0.7, color='skyblue', edgecolor='black')
        ax1.set_title('Score Distribution')
        ax1.set_xlabel('Score')
        ax1.set_ylabel('Number of Participants')
        ax1.grid(True, alpha=0.3)
        
        # 2. Individual Participant Scores (Bar Chart)
        participant_names = [result['participant_name'] for result in self.results]
        bars = ax2.bar(range(len(participant_names)), scores, color='lightcoral', alpha=0.7)
        ax2.set_title('Individual Participant Scores')
        ax2.set_xlabel('Participants')
        ax2.set_ylabel('Score')
        ax2.set_xticks(range(len(participant_names)))
        ax2.set_xticklabels(participant_names, rotation=45, ha='right')
        ax2.grid(True, alpha=0.3)
        
        # Add value labels on bars
        for bar, score in zip(bars, scores):
            ax2.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1, 
                    str(score), ha='center', va='bottom')
        
        # 3. Question Type Analysis
        type_a_scores = []
        type_b_scores = []
        
        for result in self.results:
            type_a_score = 0
            type_b_score = 0
            
            for i, question in enumerate(self.questions):
                if i < len(result['answers']) and result['answers'][i] == question['correct']:
                    if question['type'] == 'A':
                        type_a_score += 1
                    else:
                        type_b_score += 1
            
            type_a_scores.append(type_a_score)
            type_b_scores.append(type_b_score)
        
        question_types = ['Type A (Text)', 'Type B (Image)']
        type_means = [np.mean(type_a_scores), np.mean(type_b_scores)]
        
        bars = ax3.bar(question_types, type_means, color=['lightgreen', 'lightblue'], alpha=0.7)
        ax3.set_title('Average Score by Question Type')
        ax3.set_ylabel('Average Score')
        ax3.grid(True, alpha=0.3)
        
        # Add value labels
        for bar, mean in zip(bars, type_means):
            ax3.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05, 
                    f'{mean:.2f}', ha='center', va='bottom')
        
        # 4. Statistical Summary Box Plot
        ax4.boxplot(scores, patch_artist=True, boxprops=dict(facecolor='lightyellow', alpha=0.7))
        ax4.set_title('Score Distribution (Box Plot)')
        ax4.set_ylabel('Score')
        ax4.grid(True, alpha=0.3)
        
        # Add statistical annotations
        ax4.text(1.1, np.mean(scores), f'Mean: {np.mean(scores):.2f}', 
                transform=ax4.transData, fontsize=10, verticalalignment='center')
        ax4.text(1.1, np.median(scores), f'Median: {np.median(scores):.2f}', 
                transform=ax4.transData, fontsize=10, verticalalignment='center')
        
        plt.tight_layout()
        plt.savefig('quiz_analysis.png', dpi=300, bbox_inches='tight')
        plt.show()
        
        print("Visualization saved as 'quiz_analysis.png'")
    
    def detailed_analysis(self):
        """Perform detailed analysis with pandas"""
        if not self.results:
            print("No results found!")
            return
        
        # Create DataFrame
        data = []
        for result in self.results:
            row = {
                'Participant': result['participant_name'],
                'Total_Score': result['score'],
                'Timestamp': result['timestamp']
            }
            
            # Add individual question scores
            for i, question in enumerate(self.questions):
                if i < len(result['answers']):
                    row[f'Q{i+1}_Correct'] = 1 if result['answers'][i] == question['correct'] else 0
                else:
                    row[f'Q{i+1}_Correct'] = 0
            
            data.append(row)
        
        df = pd.DataFrame(data)
        
        print("\nDETAILED PANDAS ANALYSIS:")
        print("=" * 60)
        print("\nDataFrame Summary:")
        print(df.describe())
        
        print(f"\nCorrelation Matrix (Question Performance):")
        question_cols = [col for col in df.columns if col.startswith('Q')]
        if question_cols:
            correlation_matrix = df[question_cols].corr()
            print(correlation_matrix)
        
        # Save detailed results to CSV
        df.to_csv('detailed_results.csv', index=False)
        print(f"\nDetailed results saved to 'detailed_results.csv'")

def main():
    analyzer = QuizAnalyzer()
    
    if not analyzer.results:
        print("No quiz results found. Please run the quiz first!")
        return
    
    if len(analyzer.results) < 5:
        print(f"Only {len(analyzer.results)} participants found. Need at least 5 for analysis.")
        print("Please run the quiz with more participants.")
        return
    
    # Perform analysis
    analyzer.basic_statistics()
    analyzer.detailed_analysis()

if __name__ == "__main__":
    main()
