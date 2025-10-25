import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import os
import json
from datetime import datetime

class MalaysianFoodQuiz:
    def __init__(self, root):
        self.root = root
        self.root.title("Malaysian Food Knowledge Quiz")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')
        
        # Quiz data
        self.questions = []
        self.current_question = 0
        self.participant_name = ""
        self.answers = []
        self.score = 0
        
        # Load questions from file
        self.load_questions()
        
        # Create GUI elements
        self.create_widgets()
        
    def load_questions(self):
        """Load questions from question.txt file"""
        try:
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
        except FileNotFoundError:
            messagebox.showerror("Error", "question.txt file not found!")
            self.root.quit()
    
    def create_widgets(self):
        """Create the main GUI widgets"""
        # Title
        title_label = tk.Label(self.root, text="Malaysian Food Knowledge Quiz", 
                              font=("Arial", 20, "bold"), bg='#f0f0f0', fg='#2c3e50')
        title_label.pack(pady=20)
        
        # Name input frame
        self.name_frame = tk.Frame(self.root, bg='#f0f0f0')
        self.name_frame.pack(pady=20)
        
        name_label = tk.Label(self.name_frame, text="Enter your name:", 
                             font=("Arial", 12), bg='#f0f0f0')
        name_label.pack(side=tk.LEFT, padx=10)
        
        self.name_entry = tk.Entry(self.name_frame, font=("Arial", 12), width=30)
        self.name_entry.pack(side=tk.LEFT, padx=10)
        
        start_button = tk.Button(self.name_frame, text="Start Quiz", 
                                command=self.start_quiz, bg='#3498db', fg='white',
                                font=("Arial", 12, "bold"))
        start_button.pack(side=tk.LEFT, padx=10)
        
        # Quiz frame (initially hidden)
        self.quiz_frame = tk.Frame(self.root, bg='#f0f0f0')
        
        # Question display
        self.question_label = tk.Label(self.quiz_frame, text="", 
                                      font=("Arial", 14, "bold"), bg='#f0f0f0',
                                      wraplength=700, justify='center')
        self.question_label.pack(pady=20)
        
        # Image frame for Type B questions
        self.image_frame = tk.Frame(self.quiz_frame, bg='#f0f0f0')
        self.image_label = tk.Label(self.image_frame, bg='#f0f0f0')
        
        # Options frame
        self.options_frame = tk.Frame(self.quiz_frame, bg='#f0f0f0')
        
        # Selected answer variable
        self.selected_answer = tk.StringVar()
        
        # Navigation buttons
        self.nav_frame = tk.Frame(self.quiz_frame, bg='#f0f0f0')
        self.nav_frame.pack(pady=20)
        
        self.prev_button = tk.Button(self.nav_frame, text="Previous", 
                                    command=self.prev_question, bg='#95a5a6', fg='white',
                                    font=("Arial", 10))
        self.prev_button.pack(side=tk.LEFT, padx=10)
        
        self.next_button = tk.Button(self.nav_frame, text="Next", 
                                    command=self.next_question, bg='#27ae60', fg='white',
                                    font=("Arial", 10))
        self.next_button.pack(side=tk.LEFT, padx=10)
        
        self.submit_button = tk.Button(self.nav_frame, text="Submit Quiz", 
                                      command=self.submit_quiz, bg='#e74c3c', fg='white',
                                      font=("Arial", 10, "bold"))
        
        # Results frame
        self.results_frame = tk.Frame(self.root, bg='#f0f0f0')
        
    def start_quiz(self):
        """Start the quiz for the participant"""
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showerror("Error", "Please enter your name!")
            return
        
        self.participant_name = name
        self.answers = [None] * len(self.questions)
        self.current_question = 0
        
        # Hide name input and show quiz
        self.name_frame.pack_forget()
        self.quiz_frame.pack(fill=tk.BOTH, expand=True)
        
        self.display_question()
    
    def display_question(self):
        """Display the current question"""
        if self.current_question >= len(self.questions):
            return
        
        question_data = self.questions[self.current_question]
        
        # Clear previous widgets
        for widget in self.options_frame.winfo_children():
            widget.destroy()
        
        # Display question
        question_text = f"Question {self.current_question + 1}: {question_data['question']}"
        self.question_label.config(text=question_text)
        
        # Handle Type B questions (with images)
        if question_data['type'] == 'B':
            self.image_frame.pack(pady=10)
            self.display_image(question_data['id'])
        else:
            self.image_frame.pack_forget()
        
        # Display options
        self.options_frame.pack(pady=20)
        options = ['A', 'B', 'C', 'D']
        
        for i, option in enumerate(options):
            radio = tk.Radiobutton(self.options_frame, 
                                  text=f"{option}. {question_data['options'][i]}",
                                  variable=self.selected_answer,
                                  value=option,
                                  font=("Arial", 11),
                                  bg='#f0f0f0',
                                  command=self.save_answer)
            radio.pack(anchor='w', pady=5, padx=50)
        
        # Set current answer if exists
        if self.answers[self.current_question] is not None:
            self.selected_answer.set(self.answers[self.current_question])
        else:
            self.selected_answer.set("")
        
        # Update navigation buttons
        self.update_navigation_buttons()
    
    def display_image(self, question_id):
        """Display image for Type B questions"""
        try:
            # Look for image in img folder
            img_path = f"img/question_{question_id}.jpg"
            if os.path.exists(img_path):
                image = Image.open(img_path)
                image = image.resize((300, 200), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(image)
                self.image_label.config(image=photo)
                self.image_label.image = photo
                self.image_label.pack()
            else:
                # Create placeholder if image not found
                placeholder = tk.Label(self.image_frame, text="[Image Placeholder]", 
                                     font=("Arial", 12), bg='#ecf0f1', 
                                     width=30, height=8)
                placeholder.pack()
        except Exception as e:
            print(f"Error loading image: {e}")
            placeholder = tk.Label(self.image_frame, text="[Image Not Available]", 
                                 font=("Arial", 12), bg='#ecf0f1', 
                                 width=30, height=8)
            placeholder.pack()
    
    def save_answer(self):
        """Save the current answer"""
        if self.current_question < len(self.answers):
            self.answers[self.current_question] = self.selected_answer.get()
    
    def update_navigation_buttons(self):
        """Update navigation button states"""
        # Remove all buttons first
        for widget in self.nav_frame.winfo_children():
            widget.pack_forget()
        
        # Add Previous button
        if self.current_question > 0:
            self.prev_button.pack(side=tk.LEFT, padx=10)
        
        # Add Next/Submit button
        if self.current_question < len(self.questions) - 1:
            self.next_button.pack(side=tk.LEFT, padx=10)
        else:
            self.submit_button.pack(side=tk.LEFT, padx=10)
    
    def prev_question(self):
        """Go to previous question"""
        if self.current_question > 0:
            self.save_answer()
            self.current_question -= 1
            self.display_question()
    
    def next_question(self):
        """Go to next question"""
        if self.current_question < len(self.questions) - 1:
            self.save_answer()
            self.current_question += 1
            self.display_question()
    
    def submit_quiz(self):
        """Submit the quiz and calculate results"""
        self.save_answer()
        
        # Calculate score
        self.score = 0
        for i, answer in enumerate(self.answers):
            if answer == self.questions[i]['correct']:
                self.score += 1
        
        # Save results to file
        self.save_results()
        
        # Show results
        self.show_results()
    
    def save_results(self):
        """Save participant results to answers.txt"""
        try:
            # Load existing results
            results = []
            if os.path.exists('answers.txt'):
                with open('answers.txt', 'r', encoding='utf-8') as file:
                    results = json.load(file)
            
            # Add new result
            result = {
                'participant_name': self.participant_name,
                'timestamp': datetime.now().isoformat(),
                'answers': self.answers,
                'score': self.score,
                'total_questions': len(self.questions)
            }
            results.append(result)
            
            # Save updated results
            with open('answers.txt', 'w', encoding='utf-8') as file:
                json.dump(results, file, indent=2, ensure_ascii=False)
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save results: {e}")
    
    def show_results(self):
        """Display quiz results"""
        # Hide quiz frame
        self.quiz_frame.pack_forget()
        
        # Show results frame
        self.results_frame.pack(fill=tk.BOTH, expand=True)
        
        # Clear previous results
        for widget in self.results_frame.winfo_children():
            widget.destroy()
        
        # Results title
        title_label = tk.Label(self.results_frame, text="Quiz Results", 
                              font=("Arial", 18, "bold"), bg='#f0f0f0', fg='#2c3e50')
        title_label.pack(pady=20)
        
        # Participant name
        name_label = tk.Label(self.results_frame, text=f"Participant: {self.participant_name}", 
                             font=("Arial", 14), bg='#f0f0f0')
        name_label.pack(pady=10)
        
        # Score
        score_label = tk.Label(self.results_frame, text=f"Total Score: {self.score}/{len(self.questions)}", 
                              font=("Arial", 16, "bold"), bg='#f0f0f0', fg='#27ae60')
        score_label.pack(pady=10)
        
        # Results table
        table_frame = tk.Frame(self.results_frame, bg='#f0f0f0')
        table_frame.pack(pady=20)
        
        # Table headers
        headers = ['Question', 'Your Answer', 'Correct Answer', 'Status']
        for i, header in enumerate(headers):
            label = tk.Label(table_frame, text=header, font=("Arial", 10, "bold"), 
                           bg='#34495e', fg='white', width=15)
            label.grid(row=0, column=i, padx=2, pady=2)
        
        # Table data
        for i, question in enumerate(self.questions):
            # Question number
            q_label = tk.Label(table_frame, text=f"Q{i+1}", font=("Arial", 10), 
                             bg='#ecf0f1', width=15)
            q_label.grid(row=i+1, column=0, padx=2, pady=2)
            
            # User's answer
            user_answer = self.answers[i] if self.answers[i] else "No answer"
            answer_label = tk.Label(table_frame, text=user_answer, font=("Arial", 10), 
                                  bg='#ecf0f1', width=15)
            answer_label.grid(row=i+1, column=1, padx=2, pady=2)
            
            # Correct answer
            correct_label = tk.Label(table_frame, text=question['correct'], font=("Arial", 10), 
                                   bg='#ecf0f1', width=15)
            correct_label.grid(row=i+1, column=2, padx=2, pady=2)
            
            # Status
            status = "✓" if self.answers[i] == question['correct'] else "✗"
            status_color = '#27ae60' if self.answers[i] == question['correct'] else '#e74c3c'
            status_label = tk.Label(table_frame, text=status, font=("Arial", 10, "bold"), 
                                  bg='#ecf0f1', fg=status_color, width=15)
            status_label.grid(row=i+1, column=3, padx=2, pady=2)
        
        # Buttons
        button_frame = tk.Frame(self.results_frame, bg='#f0f0f0')
        button_frame.pack(pady=20)
        
        new_quiz_button = tk.Button(button_frame, text="Take Another Quiz", 
                                   command=self.restart_quiz, bg='#3498db', fg='white',
                                   font=("Arial", 12))
        new_quiz_button.pack(side=tk.LEFT, padx=10)
        
        quit_button = tk.Button(button_frame, text="Quit", 
                               command=self.root.quit, bg='#e74c3c', fg='white',
                               font=("Arial", 12))
        quit_button.pack(side=tk.LEFT, padx=10)
    
    def restart_quiz(self):
        """Restart the quiz for a new participant"""
        self.results_frame.pack_forget()
        self.name_frame.pack(pady=20)
        self.name_entry.delete(0, tk.END)
        self.participant_name = ""
        self.answers = []
        self.score = 0
        self.current_question = 0

def main():
    root = tk.Tk()
    app = MalaysianFoodQuiz(root)
    root.mainloop()

if __name__ == "__main__":
    main()
