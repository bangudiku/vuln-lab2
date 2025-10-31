class ChallengeSolution:
    def __init__(self, challenge_id):
        self.challenge_id = challenge_id
        self.steps = []
        self.tools_used = []
        self.references = []
        
    def add_step(self, description, code=None, screenshot=None):
        self.steps.append({
            'step_number': len(self.steps) + 1,
            'description': description,
            'code': code,
            'screenshot': screenshot
        })
    
    def add_tool(self, tool_name, purpose):
        self.tools_used.append({
            'name': tool_name,
            'purpose': purpose
        })
    
    def add_reference(self, title, url):
        self.references.append({
            'title': title,
            'url': url
        })
    
    def get_solution(self):
        return {
            'challenge_id': self.challenge_id,
            'steps': self.steps,
            'tools_used': self.tools_used,
            'references': self.references
        }