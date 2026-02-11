import time
import json
import threading
import requests
import random
import os
import html

class ScienceBrainTrainer:
    def __init__(self):
        self.score = 0
        self.total_rounds = 10
        self.progress_file = "science_progress.json"
        
        # Local Backup for offline play
        self.local_vault = [
            {"q": "What is the center of an atom called?", "a": "Nucleus"},
            {"q": "What do bees collect from flowers to make honey?", "a": "Nectar"},
            {"q": "Which planet is known as the Red Planet?", "a": "Mars"},
            {"q": "What is the hardest natural substance on Earth?", "a": "Diamond"}
        ]

    def fetch_science_questions(self):
        """Fetches 10 easy science questions from the API."""
        try:
            # Category 17 is Science & Nature, Difficulty set to Easy
            url = "https://opentdb.com/api.php?amount=10&category=17&difficulty=easy&type=multiple"
            response = requests.get(url, timeout=5)
            data = response.json()
            
            if data['response_code'] == 0:
                questions = []
                for item in data['results']:
                    questions.append({
                        "q": html.unescape(item['question']),
                        "a": html.unescape(item['correct_answer'])
                    })
                return questions
            return random.sample(self.local_vault * 3, 10)
        except:
            print("\n[Mode] Offline: Loading local science files...")
            return random.sample(self.local_vault * 3, 10)

    def save_to_history(self):
        """Updates the JSON file with your progress."""
        history = []
        if os.path.exists(self.progress_file):
            with open(self.progress_file, "r") as f:
                try:
                    history = json.load(f)
                except: history = []
        
        history.append({
            "timestamp": time.strftime("%Y-%m-%d %H:%M"),
            "correct": self.score,
            "total": self.total_rounds
        })

        with open(self.progress_file, "w") as f:
            json.dump(history, f, indent=4)
        print(f"\n[System] Progress updated in {self.progress_file}")

    def start(self):
        questions = self.fetch_science_questions()
        
        print(f"\n{'*'*45}")
        print("   EVERYDAY SCIENCE: HUMAN VS COMPUTER   ")
        print(f"{'*'*45}")
        print("You have 15 seconds to answer before the computer wins!")

        for i, item in enumerate(questions):
            print(f"\nQ{i+1}: {item['q']}")
            
            user_ans = [None]
            def timer_input():
                user_ans[0] = input("Your Answer: ").strip()

            # 15s Countdown Logic
            t = threading.Thread(target=timer_input)
            t.daemon = True
            t.start()

            start_t = time.time()
            while time.time() - start_t < 15:
                if user_ans[0] is not None:
                    break
                time.sleep(0.1)

            if user_ans[0] is None:
                print(f"\n⏰ TIME EXPIRED! Computer wins this round. (Answer: {item['a']})")
            elif user_ans[0].lower() == item['a'].lower():
                print("✨ CORRECT! You beat the machine.")
                self.score += 1
            else:
                print(f"❌ WRONG. The machine was smarter. (Correct: {item['a']})")

        print(f"\n--- SESSION ENDED ---")
        print(f"Final Result: {self.score}/{self.total_rounds}")
        self.save_to_history()

if __name__ == "__main__":
    game = ScienceBrainTrainer()
    game.start()