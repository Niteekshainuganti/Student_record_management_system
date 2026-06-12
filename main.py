

import sqlite3
from flask import Flask, render_template_string, request, redirect, url_for

app = Flask(__name__)

# --- DATABASE LOGIC ---
def create_table():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS students (
        name TEXT, roll TEXT, math INTEGER, science INTEGER, english INTEGER, total INTEGER, average REAL, grade TEXT
    )
    """)
    conn.commit()
    conn.close()

# --- PROFESSIONAL CSS STYLE HEADER ---
# This style block makes the layout look crisp, modern, and business-ready.
CSS_STYLE = """
<style>
    * { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; box-sizing: border-box; margin: 0; padding: 0; }
    body { background-color: #f4f6f9; color: #333; padding: 40px; display: flex; flex-direction: column; align-items: center; }
    .container { background: #ffffff; padding: 30px; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); width: 100%; max-width: 650px; margin-bottom: 20px; }
    h2 { color: #1e3a8a; margin-bottom: 20px; font-size: 24px; border-bottom: 2px solid #e5e7eb; padding-bottom: 10px; }
    h3 { color: #1e3a8a; margin: 20px 0 10px 0; }
    label { font-weight: 600; font-size: 14px; color: #4b5563; display: block; margin-bottom: 6px; }
    input[type="text"], input[type="number"] { width: 100%; padding: 10px; margin-bottom: 15px; border: 1px solid #d1d5db; border-radius: 4px; font-size: 14px; transition: 0.2s; }
    input:focus { border-color: #3b82f6; outline: none; box-shadow: 0 0 0 3px rgba(59,130,246,0.2); }
    button { background-color: #1e3a8a; color: white; border: none; padding: 12px 20px; font-size: 14px; font-weight: bold; border-radius: 4px; cursor: pointer; width: 100%; transition: 0.2s; }
    button:hover { background-color: #1d4ed8; }
    table { width: 100%; border-collapse: collapse; margin-top: 15px; background: white; }
    th { background-color: #1e3a8a; color: white; text-align: left; padding: 12px; font-size: 14px; }
    td { padding: 12px; border-bottom: 1px solid #e5e7eb; font-size: 14px; }
    tr:hover { background-color: #f8fafc; }
    .badge { background: #dcfce7; color: #15803d; padding: 4px 8px; border-radius: 4px; font-weight: bold; }
    .nav-links { display: flex; gap: 15px; margin-top: 15px; font-size: 14px; }
    .nav-links a { color: #2563eb; text-decoration: none; font-weight: 500; }
    .nav-links a:hover { text-decoration: underline; }
    .error { color: #dc2626; font-weight: 600; margin-top: 10px; }
</style>
"""

# --- PROFESSIONAL HTML TEMPLATES ---
ADD_STUDENT_HTML = CSS_STYLE + """
<!DOCTYPE html>
<html>
<head><title>Academic Report Portal</title></head>
<body>
    <div class="container">
        <h2>Student Information Registry</h2>
        <form method="POST" action="/">
            <label>Full Name</label>
            <input type="text" name="name" placeholder="e.g. John Doe" required>
            
            <label>Roll Number / Registration ID</label>
            <input type="text" name="roll" placeholder="e.g. STU-101" required>
            
            <label>Mathematics Grade Marks</label>
            <input type="number" name="math" min="0" max="100" placeholder="0 - 100" required>
            
            <label>Science Grade Marks</label>
            <input type="number" name="science" min="0" max="100" placeholder="0 - 100" required>
            
            <label>English Grade Marks</label>
            <input type="number" name="english" min="0" max="100" placeholder="0 - 100" required>
            
            <button type="submit">Process & Generate Report Card</button>
        </form>
        <div class="nav-links">
            <a href="/view"> View All Records</a> | 
            <a href="/search"> Search Registry</a>
        </div>
    </div>
</body>
</html>
"""

VIEW_STUDENTS_HTML = CSS_STYLE + """
<!DOCTYPE html>
<html>
<head><title>Academic Dashboard</title></head>
<body>
    <div class="container" style="max-width: 900px;">
        <h2>Performance Evaluation Ledger</h2>
        <table>
            <tr>
                <th>Name</th>
                <th>Roll No</th>
                <th>Math</th>
                <th>Science</th>
                <th>English</th>
                <th>Total</th>
                <th>Average</th>
                <th>Grade</th>
            </tr>
            {% for student in students %}
            <tr>
                <td>{{ student[0] }}</td>
                <td>{{ student[1] }}</td>
                <td>{{ student[2] }}</td>
                <td>{{ student[3] }}</td>
                <td>{{ student[4] }}</td>
                <td>{{ student[5] }}</td>
                <td>{{ student[6] }}%</td>
                <td><span class="badge">{{ student[7] }}</span></td>
            </tr>
            {% endfor %}
        </table>
        <div class="nav-links">
            <a href="/"> Add New Student</a> | 
            <a href="/search"> Search Records</a>
        </div>
    </div>
</body>
</html>
"""

SEARCH_STUDENT_HTML = CSS_STYLE + """
<!DOCTYPE html>
<html>
<head><title>Search Registry</title></head>
<body>
    <div class="container">
        <h2>Report Retrieval System</h2>
        <form method="POST">
            <label>Enter Search Roll Number</label>
            <input type="text" name="roll" placeholder="e.g. STU-101" required>
            <button type="submit">Verify & Fetch Data</button>
        </form>
        
        {% if searched %}
            {% if student %}
                <h3>Match Found:</h3>
                <table>
                    <tr>
                        <th>Name</th>
                        <th>Roll No</th>
                        <th>Total</th>
                        <th>Average</th>
                        <th>Grade</th>
                    </tr>
                    <tr>
                        <td>{{ student[0] }}</td>
                        <td>{{ student[1] }}</td>
                        <td>{{ student[5] }}</td>
                        <td>{{ student[6] }}%</td>
                        <td><span class="badge">{{ student[7] }}</span></td>
                    </tr>
                </table>
            {% else %}
                <p class="error"> No active record found matching that entry.</p>
            {% endif %}
        {% endif %}
        <div class="nav-links">
            <a href="/"> Return to Main Form</a> | 
            <a href="/view"> View Ledger</a>
        </div>
    </div>
</body>
</html>
"""

# --- WEBSITE ROUTES ---
@app.route('/', methods=['GET', 'POST'])
def add_student():
    create_table()
    if request.method == 'POST':
        name = request.form['name']
        roll = request.form['roll']
        math = request.form['math']
        science = request.form['science']
        english = request.form['english']
        
        total = int(math) + int(science) + int(english)
        average = total / 3
        if average >= 90: grade = "A+"
        elif average >= 75: grade = "A"
        elif average >= 60: grade = "B"
        elif average >= 50: grade = "C"
        else: grade = "Fail"

        conn = sqlite3.connect("students.db")
        cur = conn.cursor()
        cur.execute("INSERT INTO students VALUES (?, ?, ?, ?, ?, ?, ?, ?)", (name, roll, math, science, english, total, round(average, 2), grade))
        conn.commit()
        conn.close()
        return redirect(url_for('view_students'))
        
    return render_template_string(ADD_STUDENT_HTML)

@app.route('/view')
def view_students():
    create_table()
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute("SELECT * FROM students")
    all_students = cur.fetchall()
    conn.close()
    return render_template_string(VIEW_STUDENTS_HTML, students=all_students)

@app.route('/search', methods=['GET', 'POST'])
def search_student_page():
    create_table()
    student_data = None
    searched = False
    if request.method == 'POST':
        roll_to_search = request.form['roll']
        conn = sqlite3.connect("students.db")
        cur = conn.cursor()
        cur.execute("SELECT * FROM students WHERE roll = ?", (roll_to_search,))
        student_data = cur.fetchone()
        conn.close()
        searched = True
    return render_template_string(SEARCH_STUDENT_HTML, student=student_data, searched=searched)

if __name__ == '__main__':
    app.run(debug=True)