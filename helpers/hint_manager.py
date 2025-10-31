from datetime import datetime
import json

class HintManager:
    def __init__(self):
        self.hints_file = 'data/hints.json'
        self.solutions_file = 'data/solutions.json'
        
    def get_progressive_hints(self, challenge_id, hint_level=1):
        with open(self.hints_file, 'r') as f:
            hints = json.load(f)
            
        challenge_hints = hints.get(str(challenge_id), [])
        if hint_level <= len(challenge_hints):
            return {
                'hint': challenge_hints[hint_level-1],
                'has_more': hint_level < len(challenge_hints),
                'hint_cost': hint_level * 10  # Points deducted for using hints
            }
        return None
    
    def get_solution(self, challenge_id):
        with open(self.solutions_file, 'r') as f:
            solutions = json.load(f)
        return solutions.get(str(challenge_id))