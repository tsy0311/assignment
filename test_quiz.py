"""
Test script to simulate 5 participants taking the quiz
This creates sample data for demonstration purposes
"""

import json
import random
from datetime import datetime, timedelta

def create_sample_data():
    """Create sample quiz data for 5 participants"""
    
    # Sample participants
    participants = [
        "Ahmad Rahman",
        "Siti Nurhaliza", 
        "Muhammad Ali",
        "Priya Devi",
        "Lim Wei Ming"
    ]
    
    # Correct answers for the 4 questions
    correct_answers = ['A', 'A', 'B', 'A']
    
    # Generate sample results
    results = []
    base_time = datetime.now()
    
    for i, name in enumerate(participants):
        # Simulate realistic answers (some correct, some wrong)
        answers = []
        for j, correct in enumerate(correct_answers):
            # 70% chance of getting the correct answer
            if random.random() < 0.7:
                answers.append(correct)
            else:
                # Random wrong answer
                wrong_options = ['A', 'B', 'C', 'D']
                wrong_options.remove(correct)
                answers.append(random.choice(wrong_options))
        
        # Calculate score
        score = sum(1 for ans, correct in zip(answers, correct_answers) if ans == correct)
        
        result = {
            'participant_name': name,
            'timestamp': (base_time + timedelta(minutes=i*5)).isoformat(),
            'answers': answers,
            'score': score,
            'total_questions': 4
        }
        results.append(result)
    
    # Save to answers.txt
    with open('answers.txt', 'w', encoding='utf-8') as file:
        json.dump(results, file, indent=2, ensure_ascii=False)
    
    print("Sample data created successfully!")
    print(f"Created results for {len(participants)} participants:")
    for result in results:
        print(f"- {result['participant_name']}: {result['score']}/4")

if __name__ == "__main__":
    create_sample_data()
