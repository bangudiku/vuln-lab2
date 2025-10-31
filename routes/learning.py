from flask import jsonify, request, render_template
from flask_login import login_required, current_user
from models.challenge import Challenge
from models.learning import LearningProgress, VulnerabilityExplanation
from utils.learning_paths import get_next_challenges
from datetime import datetime

@app.route('/api/challenge/<int:id>/solution', methods=['POST'])
@login_required
def submit_solution(id):
    solution = request.json.get('solution')
    
    tracker = LearningProgress()
    feedback = tracker.track_solution(current_user.id, id, solution)
    
    if feedback["correct"]:
        # Get detailed vulnerability explanation
        vuln_exp = VulnerabilityExplanation(id)
        detailed_feedback = {
            "success": True,
            "message": "Congratulations! Challenge completed successfully.",
            "explanation": {
                "vulnerability": vuln_exp.get_description(),
                "impact": vuln_exp.get_impact(),
                "attack_vector": vuln_exp.get_attack_vector(),
                "mitigation": vuln_exp.get_mitigation_steps(),
                "real_world_examples": vuln_exp.get_examples()
            },
            "learning_points": feedback["learning_points"],
            "next_steps": get_next_challenges(current_user.id, id),
            "resources": vuln_exp.get_resources(),
            "completion_time": datetime.now().isoformat()
        }
        
        # Log successful completion
        tracker.log_completion(current_user.id, id, solution)
        
        return jsonify(detailed_feedback)
    
    # If solution is incorrect, provide progressive hints
    return jsonify({
        "success": False,
        "hint": tracker.get_next_hint(current_user.id, id),
        "attempts_remaining": tracker.get_remaining_attempts(current_user.id, id),
        "suggestion": "Try analyzing the request/response pattern. Use Burp Suite to intercept traffic."
    })

@app.route('/challenge/<int:id>/walkthrough')
@login_required
def get_walkthrough(id):
    # Only available after multiple failed attempts or time limit
    if tracker.can_access_walkthrough(current_user.id, id):
        vuln_exp = VulnerabilityExplanation(id)
        return render_template('walkthrough.html', 
            challenge_id=id,
            steps=vuln_exp.get_walkthrough_steps(),
            tools=vuln_exp.get_required_tools(),
            code_examples=vuln_exp.get_code_examples()
        )
    
    return jsonify({
        "error": "Walkthrough not available yet. Try solving the challenge first!"
    }), 403

@app.route('/api/challenge/<int:id>/progress')
@login_required
def get_learning_progress(id):
    progress = tracker.get_user_progress(current_user.id, id)
    return jsonify({
        "completed_steps": progress.completed_steps,
        "hints_used": progress.hints_used,
        "time_spent": progress.time_spent,
        "related_vulnerabilities": progress.get_related_vulns(),
        "skill_progress": progress.get_skill_progress()
    })