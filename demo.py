"""
Demo script to show the quiz application features
"""

import tkinter as tk
from tkinter import messagebox
import json
import os

def show_quiz_design():
    """Display the quiz design and questions"""
    
    root = tk.Tk()
    root.title("Malaysian Food Quiz - Design Preview")
    root.geometry("900x700")
    root.configure(bg='#f0f0f0')
    
    # Title
    title_label = tk.Label(root, text="Malaysian Food Knowledge Quiz - Design", 
                          font=("Arial", 18, "bold"), bg='#f0f0f0', fg='#2c3e50')
    title_label.pack(pady=20)
    
    # Questions display
    questions_frame = tk.Frame(root, bg='#f0f0f0')
    questions_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
    
    # Load and display questions
    try:
        with open('question.txt', 'r', encoding='utf-8') as file:
            lines = file.readlines()
            
        for i, line in enumerate(lines):
            parts = line.strip().split(':')
            if len(parts) >= 6:
                question_frame = tk.Frame(questions_frame, bg='white', relief='raised', bd=1)
                question_frame.pack(fill='x', pady=10, padx=10)
                
                # Question header
                header_frame = tk.Frame(question_frame, bg='#3498db', height=40)
                header_frame.pack(fill='x')
                header_frame.pack_propagate(False)
                
                q_type = "Text Question" if parts[1] == 'A' else "Image Question"
                header_label = tk.Label(header_frame, text=f"Question {i+1} ({q_type})", 
                                      font=("Arial", 12, "bold"), bg='#3498db', fg='white')
                header_label.pack(pady=10)
                
                # Question content
                content_frame = tk.Frame(question_frame, bg='white')
                content_frame.pack(fill='x', padx=20, pady=15)
                
                question_text = tk.Label(content_frame, text=parts[2], 
                                       font=("Arial", 11), bg='white', wraplength=800,
                                       justify='left')
                question_text.pack(anchor='w', pady=5)
                
                # Options
                options = ['A', 'B', 'C', 'D']
                for j, option in enumerate(options):
                    if j+3 < len(parts):
                        option_text = f"{option}. {parts[j+3]}"
                        if option == parts[7]:  # Correct answer
                            option_label = tk.Label(content_frame, text=option_text, 
                                                  font=("Arial", 10, "bold"), 
                                                  bg='white', fg='#27ae60')
                        else:
                            option_label = tk.Label(content_frame, text=option_text, 
                                                  font=("Arial", 10), bg='white')
                        option_label.pack(anchor='w', padx=20, pady=2)
                
                # Correct answer indicator
                correct_label = tk.Label(content_frame, text=f"✓ Correct Answer: {parts[7]}", 
                                       font=("Arial", 10, "bold"), bg='white', fg='#27ae60')
                correct_label.pack(anchor='w', padx=20, pady=5)
    
    except FileNotFoundError:
        error_label = tk.Label(questions_frame, text="question.txt file not found!", 
                              font=("Arial", 12), bg='#f0f0f0', fg='red')
        error_label.pack(pady=50)
    
    # Close button
    close_button = tk.Button(root, text="Close", command=root.destroy, 
                            bg='#e74c3c', fg='white', font=("Arial", 12))
    close_button.pack(pady=20)
    
    root.mainloop()

def show_sample_results():
    """Display sample results from the analysis"""
    
    root = tk.Tk()
    root.title("Sample Quiz Results")
    root.geometry("800x600")
    root.configure(bg='#f0f0f0')
    
    # Title
    title_label = tk.Label(root, text="Sample Quiz Results - 5 Participants", 
                          font=("Arial", 16, "bold"), bg='#f0f0f0', fg='#2c3e50')
    title_label.pack(pady=20)
    
    # Results display
    results_frame = tk.Frame(root, bg='#f0f0f0')
    results_frame.pack(fill=tk.BOTH, expand=True, padx=20)
    
    try:
        with open('answers.txt', 'r', encoding='utf-8') as file:
            results = json.load(file)
        
        # Summary
        summary_frame = tk.Frame(results_frame, bg='white', relief='raised', bd=1)
        summary_frame.pack(fill='x', pady=10)
        
        summary_label = tk.Label(summary_frame, text="QUIZ SUMMARY", 
                                font=("Arial", 14, "bold"), bg='white', fg='#2c3e50')
        summary_label.pack(pady=10)
        
        total_participants = len(results)
        total_questions = results[0]['total_questions'] if results else 0
        scores = [r['score'] for r in results]
        avg_score = sum(scores) / len(scores) if scores else 0
        
        stats_text = f"""Total Participants: {total_participants}
Total Questions: {total_questions}
Average Score: {avg_score:.2f}
Highest Score: {max(scores) if scores else 0}
Lowest Score: {min(scores) if scores else 0}"""
        
        stats_label = tk.Label(summary_frame, text=stats_text, 
                              font=("Arial", 11), bg='white', justify='left')
        stats_label.pack(pady=10)
        
        # Individual results
        results_label = tk.Label(results_frame, text="INDIVIDUAL RESULTS", 
                                font=("Arial", 14, "bold"), bg='#f0f0f0', fg='#2c3e50')
        results_label.pack(pady=(20, 10))
        
        for i, result in enumerate(results):
            result_frame = tk.Frame(results_frame, bg='white', relief='raised', bd=1)
            result_frame.pack(fill='x', pady=5)
            
            result_text = f"{i+1}. {result['participant_name']}: {result['score']}/{result['total_questions']} ({result['score']/result['total_questions']*100:.1f}%)"
            result_label = tk.Label(result_frame, text=result_text, 
                                   font=("Arial", 11), bg='white')
            result_label.pack(pady=10)
    
    except FileNotFoundError:
        error_label = tk.Label(results_frame, text="No results found. Run the quiz first!", 
                              font=("Arial", 12), bg='#f0f0f0', fg='red')
        error_label.pack(pady=50)
    
    # Close button
    close_button = tk.Button(root, text="Close", command=root.destroy, 
                            bg='#e74c3c', fg='white', font=("Arial", 12))
    close_button.pack(pady=20)
    
    root.mainloop()

def main():
    """Main demo function"""
    root = tk.Tk()
    root.title("Malaysian Food Quiz - Demo Menu")
    root.geometry("400x300")
    root.configure(bg='#f0f0f0')
    
    # Title
    title_label = tk.Label(root, text="Malaysian Food Quiz Demo", 
                          font=("Arial", 18, "bold"), bg='#f0f0f0', fg='#2c3e50')
    title_label.pack(pady=30)
    
    # Buttons
    button_frame = tk.Frame(root, bg='#f0f0f0')
    button_frame.pack(pady=20)
    
    design_button = tk.Button(button_frame, text="View Quiz Design", 
                             command=show_quiz_design, bg='#3498db', fg='white',
                             font=("Arial", 12), width=20, height=2)
    design_button.pack(pady=10)
    
    results_button = tk.Button(button_frame, text="View Sample Results", 
                              command=show_sample_results, bg='#27ae60', fg='white',
                              font=("Arial", 12), width=20, height=2)
    results_button.pack(pady=10)
    
    run_button = tk.Button(button_frame, text="Run Main Quiz", 
                          command=lambda: os.system("python main.py"), 
                          bg='#e74c3c', fg='white',
                          font=("Arial", 12), width=20, height=2)
    run_button.pack(pady=10)
    
    close_button = tk.Button(button_frame, text="Exit", 
                            command=root.destroy, bg='#95a5a6', fg='white',
                            font=("Arial", 12), width=20, height=2)
    close_button.pack(pady=10)
    
    root.mainloop()

if __name__ == "__main__":
    main()
