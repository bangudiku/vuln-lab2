from enum import Enum

class VulnerabilityType(Enum):
    XSS = "Cross-Site Scripting"
    SQLI = "SQL Injection"
    IDOR = "Insecure Direct Object Reference"
    SSRF = "Server-Side Request Forgery"
    XXE = "XML External Entity"
    RCE = "Remote Code Execution"
    CSRF = "Cross-Site Request Forgery"
    UPLOAD = "File Upload Vulnerabilities"
    JWT = "JSON Web Token"
    OAUTH = "OAuth Vulnerabilities"

class LearningResource:
    def __init__(self):
        self.resources = {
            VulnerabilityType.XSS: {
                "articles": [
                    {
                        "title": "XSS Prevention Cheat Sheet",
                        "url": "local://resources/xss/prevention.html",
                        "difficulty": "Beginner",
                        "content_path": "resources/xss/prevention.md"
                    },
                    {
                        "title": "Advanced XSS Exploitation",
                        "url": "local://resources/xss/advanced.html",
                        "difficulty": "Advanced",
                        "content_path": "resources/xss/advanced.md"
                    }
                ],
                "videos": [
                    {
                        "title": "XSS Attack Demonstrations",
                        "path": "resources/videos/xss_demos.mp4",
                        "duration": "15:30"
                    }
                ],
                "tools": [
                    {
                        "name": "XSS Hunter",
                        "description": "Tool for XSS detection and exploitation",
                        "usage_guide": "resources/tools/xss_hunter_guide.md"
                    }
                ],
                "labs": [
                    {
                        "title": "DOM-based XSS Lab",
                        "difficulty": "Medium",
                        "setup_guide": "resources/labs/dom_xss_setup.md"
                    }
                ]
            },
            VulnerabilityType.SQLI: {
                "articles": [
                    {
                        "title": "SQL Injection Fundamentals",
                        "url": "local://resources/sqli/basics.html",
                        "difficulty": "Beginner"
                    },
                    {
                        "title": "Blind SQL Injection Techniques",
                        "url": "local://resources/sqli/blind.html",
                        "difficulty": "Advanced"
                    }
                ],
                "tools": [
                    {
                        "name": "SQLMap",
                        "description": "Automated SQL injection tool",
                        "usage_guide": "resources/tools/sqlmap_guide.md"
                    }
                ]
            }
            # Add more vulnerability types and resources
        }

    def get_resources(self, vuln_type: VulnerabilityType, difficulty: str = None):
        vuln_resources = self.resources.get(vuln_type, {})
        if not difficulty:
            return vuln_resources
        
        filtered_resources = {}
        for category, items in vuln_resources.items():
            filtered_resources[category] = [
                item for item in items 
                if "difficulty" not in item or item["difficulty"] == difficulty
            ]
        return filtered_resources
