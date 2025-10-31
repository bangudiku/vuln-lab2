from flask import Blueprint, jsonify, request, session
from datetime import datetime
import subprocess
import os

api = Blueprint('api', __name__)

@api.route('/proxy/status')
def proxy_status():
    try:
        # Check if proxy is running on configured port
        result = subprocess.run(['netstat', '-an'], capture_output=True, text=True)
        proxy_active = ':8080' in result.stdout
        return jsonify({
            'active': proxy_active,
            'timestamp': datetime.now().isoformat()
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api.route('/submit-flag', methods=['POST'])
def submit_flag():
    data = request.json
    flag = data.get('flag')
    challenge_id = session.get('current_challenge')
    
    if not challenge_id:
        return jsonify({'error': 'No active challenge'}), 400
        
    # Verify flag against database
    correct_flag = verify_flag(challenge_id, flag)
    
    if correct_flag:
        # Update user progress
        update_user_progress(challenge_id)
        return jsonify({
            'correct': True,
            'points': get_challenge_points(challenge_id)
        })
    
    return jsonify({'correct': False})

@api.route('/terminal/execute', methods=['POST'])
def execute_command():
    data = request.json
    command = data.get('command')
    
    # Whitelist of allowed commands
    allowed_commands = ['ls', 'pwd', 'cat', 'echo', 'whoami']
    
    if not command:
        return jsonify({'error': 'No command provided'}), 400
        
    cmd_parts = command.split()
    if cmd_parts[0] not in allowed_commands:
        return jsonify({'error': 'Command not allowed'}), 403
    
    try:
        # Execute command in isolated environment
        result = subprocess.run(
            cmd_parts,
            capture_output=True,
            text=True,
            timeout=5,
            cwd=get_challenge_workspace()
        )
        return jsonify({
            'output': result.stdout,
            'error': result.stderr
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api.route('/notes/save', methods=['POST'])
def save_notes():
    data = request.json
    content = data.get('content')
    challenge_id = session.get('current_challenge')
    
    if not challenge_id:
        return jsonify({'error': 'No active challenge'}), 400
        
    try:
        save_user_notes(challenge_id, content)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api.route('/reset-lab', methods=['POST'])
def reset_lab():
    challenge_id = session.get('current_challenge')
    if not challenge_id:
        return jsonify({'error': 'No active challenge'}), 400
        
    try:
        # Reset challenge environment
        reset_challenge_workspace(challenge_id)
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@api.route('/get-hint')
def get_hint():
    challenge_id = session.get('current_challenge')
    if not challenge_id:
        return jsonify({'error': 'No active challenge'}), 400
        
    hint = get_challenge_hint(challenge_id)
    return jsonify({'hint': hint})

# Helper functions
def verify_flag(challenge_id, flag):
    # Implementation in database.py
    pass

def update_user_progress(challenge_id):
    # Implementation in database.py
    pass

def get_challenge_points(challenge_id):
    # Implementation in database.py
    pass

def get_challenge_workspace():
    # Return isolated directory for current challenge
    challenge_id = session.get('current_challenge')
    return os.path.join('workspaces', str(challenge_id))

def save_user_notes(challenge_id, content):
    # Save notes to user's challenge workspace
    notes_file = os.path.join(get_challenge_workspace(), 'notes.txt')
    with open(notes_file, 'w') as f:
        f.write(content)

def reset_challenge_workspace(challenge_id):
    workspace = get_challenge_workspace()
    # Clean workspace directory
    subprocess.run(['rm', '-rf', workspace])
    # Recreate clean workspace from template
    os.makedirs(workspace)
    subprocess.run(['cp', '-r', f'templates/challenge_{challenge_id}/*', workspace])