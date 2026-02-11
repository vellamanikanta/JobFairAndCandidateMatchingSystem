from flask import Flask, render_template, request, redirect, url_for
import sqlite3
from matching_logic import calculate_match

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('jobfair.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/', methods=['GET', 'POST'])
def home():
    score = None
    user_skills = ""
    candidate_name = ""
    
    # Mock Job for matching (Phase 4: this would be fetched from the jobs table)
    JOB_SKILLS = "python, flask, sql"

    if request.method == 'POST':
        candidate_name = request.form.get('name')
        user_skills = request.form.get('user_skills')
        
        # 1. Calculate the match
        score = calculate_match(user_skills, JOB_SKILLS)
        
        # 2. Save to Database
        conn = get_db_connection()
        conn.execute('INSERT INTO candidates (name, skills) VALUES (?, ?)',
                     (candidate_name, user_skills))
        conn.commit()
        conn.close()
        
    return render_template('index.html', score=score, user_skills=user_skills, name=candidate_name)
@app.route('/admin')
def admin_dashboard():
    conn = get_db_connection()
    # Fetch all candidates to show the recruiter
    candidates = conn.execute('SELECT * FROM candidates').fetchall()
    conn.close()
    return render_template('admin.html', candidates=candidates)
@app.route('/delete/<int:id>')
def delete_candidate(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM candidates WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/admin') # This takes you back to the admin page after deleting

if __name__ == '__main__':
    app.run(debug=True)