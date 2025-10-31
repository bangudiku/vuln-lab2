class ChallengeTracker:
    def __init__(self, db):
        self.db = db
        
    def track_attempt(self, user_id, challenge_id, attempt_data):
        query = """
        INSERT INTO challenge_attempts 
        (user_id, challenge_id, attempt_time, attempt_data, success)
        VALUES (?, ?, ?, ?, ?)
        """
        self.db.execute(query, (
            user_id,
            challenge_id,
            datetime.now(),
            json.dumps(attempt_data),
            attempt_data.get('success', False)
        ))
        
    def get_user_progress(self, user_id):
        query = """
        SELECT c.*, 
               MAX(ca.success) as solved,
               COUNT(ca.id) as attempts,
               MIN(CASE WHEN ca.success = 1 THEN ca.attempt_time END) as solve_time
        FROM challenges c
        LEFT JOIN challenge_attempts ca ON c.id = ca.challenge_id 
        AND ca.user_id = ?
        GROUP BY c.id
        """
        return self.db.execute(query, (user_id,)).fetchall()