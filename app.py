from flask import Flask, render_template, request, jsonify, session
from werkzeug.exceptions import HTTPException
import sqlite3
from database.helpers import (
    init_db, 
    get_filtered_challenges, 
    get_user_scores,
    get_products_by_category,
    get_user_profile,
    process_payment
)
from routes.api import api
from auth.routes import auth
from flask_login import LoginManager, login_required, current_user
from database.models import User
import os

app = Flask(__name__)
app.secret_key = os.urandom(24)
app.register_blueprint(api, url_prefix='/api')
app.register_blueprint(auth, url_prefix='/auth')

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'

@login_manager.user_loader
def load_user(user_id):
    db = next(get_db())
    return db.query(User).get(int(user_id))

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/labs')
@login_required
def labs():
    difficulty = request.args.get('difficulty', 'all')
    category = request.args.get('category', 'all')
    challenges = get_filtered_challenges(difficulty, category)
    return render_template('labs.html', challenges=challenges)

@app.route('/lab/<int:id>')
@login_required
def lab_environment(id):
    challenge = get_challenge_by_id(id)
    return render_template('lab_environment.html', challenge=challenge)

@app.route('/scoreboard')
def scoreboard():
    scores = get_user_scores()
    return render_template('scoreboard.html', scores=scores)

@app.route('/api/products', methods=['GET'])
def get_products():
    category = request.args.get('category')
    return jsonify(get_products_by_category(category))

@app.route('/api/user/profile', methods=['GET', 'POST'])
def user_profile():
    user_id = request.args.get('id')
    return jsonify(get_user_profile(user_id))

@app.route('/api/checkout', methods=['POST'])
def checkout():
    data = request.json
    return process_payment(data)

@app.errorhandler(Exception)
def handle_error(error):
    if isinstance(error, HTTPException):
        return render_template('errors/error.html', 
                             error=error,
                             code=error.code), error.code
    
    # Log the error but don't show details to user
    app.logger.error(f'Server Error: {str(error)}')
    return render_template('errors/500.html'), 500

@app.errorhandler(sqlite3.Error)
def handle_sqlite_error(error):
    app.logger.error(f'Database Error: {str(error)}')
    return render_template('errors/db_error.html'), 500

# Add health check endpoint
@app.route('/health')
def health_check():
    try:
        # Check database connection
        db = next(get_db())
        db.execute('SELECT 1')
        return jsonify({'status': 'healthy'})
    except Exception as e:
        return jsonify({'status': 'unhealthy', 'reason': str(e)}), 500

if __name__ == '__main__':
    init_db()
    app.run(debug=True)