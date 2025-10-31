class ChallengeExplanation:
    def __init__(self):
        self.explanations = {
            # IDOR Challenge Example
            "1": {
                "title": "Basic IDOR Vulnerability",
                "steps": [
                    {
                        "step": 1,
                        "action": "Identify the vulnerability",
                        "details": """When accessing user profile at /api/user/1, noticed the ID parameter is directly used:
                        - Original URL: /api/user/1
                        - Modified URL: /api/user/2
                        This indicates no proper authorization checks."""
                    },
                    {
                        "step": 2,
                        "action": "Exploit explanation",
                        "details": """IDOR (Insecure Direct Object References) occurs when:
                        1. Application uses user-supplied input
                        2. No authorization checks
                        3. Sequential or predictable IDs
                        
                        Impact:
                        - Unauthorized access to user data
                        - Privacy breach
                        - Data leak"""
                    },
                    {
                        "step": 3,
                        "action": "Prevention methods",
                        "details": """To prevent IDOR:
                        1. Implement proper access controls
                        2. Use UUID instead of sequential IDs
                        3. Verify user permissions
                        4. Implement session-based authorization"""
                    }
                ],
                "references": [
                    "OWASP IDOR: https://owasp.org/www-project-top-ten/2017/A5_2017-Broken_Access_Control",
                    "PortSwigger IDOR: https://portswigger.net/web-security/access-control/idor"
                ],
                "tools_used": [
                    {
                        "name": "Burp Suite",
                        "purpose": "Intercept and modify requests"
                    }
                ],
                "code_examples": {
                    "vulnerable": """
                    @app.route('/api/user/<id>')
                    def get_user(id):
                        return db.query(f"SELECT * FROM users WHERE id={id}")
                    """,
                    "fixed": """
                    @app.route('/api/user/<id>')
                    @login_required
                    def get_user(id):
                        if not current_user.can_access(id):
                            return abort(403)
                        return db.query("SELECT * FROM users WHERE id=?", [id])
                    """
                }
            },

            # SQL Injection Challenge Example
            "2": {
                "title": "SQL Injection in Login Form",
                "steps": [
                    {
                        "step": 1,
                        "action": "Identify vulnerable input",
                        "details": """Login form accepts username/password without proper sanitization:
                        1. Input: username=' OR '1'='1
                        2. Results in always true condition
                        3. Bypasses authentication"""
                    },
                    {
                        "step": 2,
                        "action": "Understanding the vulnerability",
                        "details": """SQL Injection occurs because:
                        1. Direct string concatenation in SQL query
                        2. No input validation
                        3. No prepared statements
                        
                        Impact:
                        - Unauthorized access
                        - Data breach
                        - System compromise"""
                    }
                ],
                "references": [
                    "OWASP SQL Injection: https://owasp.org/www-community/attacks/SQL_Injection",
                    "PortSwigger SQL Injection: https://portswigger.net/web-security/sql-injection"
                ]
            }
            # Add more challenges with detailed explanations
        }

    def get_explanation(self, challenge_id):
        return self.explanations.get(str(challenge_id))

    def get_prevention_tips(self, challenge_id):
        explanation = self.get_explanation(challenge_id)
        if explanation:
            return [step for step in explanation["steps"] 
                   if step["action"].lower().startswith("prevent")]