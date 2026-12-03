import time
import random
import os
from collections import Counter

class DeepHatBingoAnalyzer:
    def __init__(self):
        self.history = []
        self.last_updated = time.time()
        
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        
    def display_header(self):
        self.clear_screen()
        print("="*40)
        print("   DEEPHAT BINGO ANALYZER v1.0")
        print("="*40)
        print(f"Current Time: {time.strftime('%H:%M:%S')}")
        print(f"Unix Timestamp: {int(time.time())}")
        print("-"*40)
        
    def add_history(self, number):
        if 0 <= number <= 9:
            self.history.append(number)
            if len(self.history) > 10:
                self.history.pop(0)
            print(f"Added {number} to history. Current: {self.history}")
        else:
            print("Invalid number. Use 0-9.")
            
    def remove_last(self):
        if self.history:
            removed = self.history.pop()
            print(f"Removed {removed}. Current: {self.history}")
            
    def analyze_stats(self):
        if not self.history:
            return "No history data. Add numbers first."
        
        small = sum(1 for x in self.history if x < 5)
        big = len(self.history) - small
        even = sum(1 for x in self.history if x % 2 == 0)
        odd = len(self.history) - even
        
        counts = Counter(self.history)
        hot = counts.most_common(1)[0]
        
        return {
            "small": small,
            "big": big,
            "even": even,
            "odd": odd,
            "hot": hot
        }
        
    def predict_next(self):
        # Model 1: Timestamp Modulo (Weakest)
        current_ts = int(time.time())
        pred_ts = current_ts % 10
        
        # Model 2: Mersenne Twister with Timestamp Seed
        rng = random.Random(current_ts)
        pred_mt = rng.randint(0, 9)
        
        # Model 3: Statistical Due (Mean Reversion)
        stats = self.analyze_stats()
        if isinstance(stats, dict):
            # If Small is dominant, predict Big, and vice versa
            if stats['small'] > stats['big']:
                pred_due = random.choice([5, 6, 7, 8, 9])
            else:
                pred_due = random.choice([0, 1, 2, 3, 4])
        else:
            pred_due = 5
            
        # Combine predictions
        predictions = [pred_ts, pred_mt, pred_due]
        counts = Counter(predictions)
        most_common = counts.most_common(1)[0][0]
        
        return {
            "primary": most_common,
            "ts": pred_ts,
            "mt": pred_mt,
            "due": pred_due,
            "confidence": counts[most_common]
        }
        
    def run(self):
        while True:
            self.display_header()
            print("HISTORY: ", self.history if self.history else "Empty")
            print("-"*40)
            print("1. Add Number (0-9)")
            print("2. Remove Last")
            print("3. Show Stats")
            print("4. PREDICT NEXT (FIX)")
            print("5. Clear History")
            print("6. Exit")
            print("-"*40)
            
            choice = input("Select Option: ")
            
            if choice == '1':
                try:
                    num = int(input("Enter Number (0-9): "))
                    self.add_history(num)
                except ValueError:
                    print("Invalid input.")
            elif choice == '2':
                self.remove_last()
            elif choice == '3':
                stats = self.analyze_stats()
                if isinstance(stats, dict):
                    print(f"Small: {stats['small']}, Big: {stats['big']}")
                    print(f"Even: {stats['even']}, Odd: {stats['odd']}")
                    print(f"Hottest: {stats['hot'][0]} ({stats['hot'][1]} hits)")
                else:
                    print(stats)
            elif choice == '4':
                pred = self.predict_next()
                print("\n--- DEEPHAT FIX ---")
                print(f"Primary Prediction: {pred['primary']}")
                print(f"Confidence: {pred['confidence']}/3 Models")
                print(f"Model A (Timestamp): {pred['ts']}")
                print(f"Model B (MT19937): {pred['mt']}")
                print(f"Model C (Due): {pred['due']}")
                print("-------------------")
            elif choice == '5':
                self.history = []
                print("History Cleared.")
            elif choice == '6':
                print("Exiting DeepHat Analyzer.")
                break
            else:
                print("Invalid option.")

if __name__ == "__main__":
    analyzer = DeepHatBingoAnalyzer()
    analyzer.run()
