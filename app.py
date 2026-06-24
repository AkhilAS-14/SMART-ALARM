from flask import Flask, render_template, request, redirect
import sqlite3
import hashlib


app = Flask(__name__)


def encrypt_password(password):
    return hashlib.sha256(password.encode()).hexdigest()



@app.route('/')
def home():
    return '<h1>Welcome to Smart Group Alarm System</h1>'



# ---------------- REGISTER ----------------

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        encrypted = encrypt_password(password)

        conn = sqlite3.connect('alarm.db')
        cur = conn.cursor()

        try:

            cur.execute(

                '''

                INSERT INTO users(username,password)

                VALUES(?,?)

                ''',

                (username, encrypted)

            )

            conn.commit()

            message = "Registration Successful"

        except:

            message = "Username already exists"

        conn.close()

        return message

    return render_template('register.html')



# ---------------- LOGIN ----------------

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        encrypted = encrypt_password(password)

        conn = sqlite3.connect('alarm.db')
        cur = conn.cursor()

        cur.execute(

            '''

            SELECT *

            FROM users

            WHERE username=?

            AND password=?

            ''',

            (username, encrypted)

        )

        user = cur.fetchone()

        conn.close()

        if user:

            return redirect('/dashboard')

        else:

            return "Invalid Username or Password"

    return render_template('login.html')



# ---------------- DASHBOARD ----------------

@app.route('/dashboard')
def dashboard():

    return render_template(

        'dashboard.html'

    )



# ---------------- GROUPS ----------------

@app.route('/groups', methods=['GET', 'POST'])
def groups():

    conn = sqlite3.connect(

        'alarm.db'

    )

    cur = conn.cursor()


    if request.method == 'POST':


        group_name = request.form[

            'group_name'

        ]


        cur.execute(

            '''

            INSERT INTO groups_table

            (group_name)

            VALUES(?)

            '''

            ,

            (

                group_name,

            )

        )


        conn.commit()



    cur.execute(

        '''

        SELECT *

        FROM groups_table

        '''

    )


    groups = cur.fetchall()


    conn.close()


    return render_template(

        'groups.html',

        groups=groups

    )



# ---------------- MEMBERS ----------------
@app.route('/members')
def members():

    conn = sqlite3.connect('alarm.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM users")
    members = cur.fetchall()

    conn.close()

    return render_template("members.html", members=members)

# ---------------- ALARMS ----------------

@app.route('/alarms', methods=['GET', 'POST'])
def alarms():

    conn = sqlite3.connect('alarm.db')
    cur = conn.cursor()

    # Add new alarm
    if request.method == 'POST':
        group_id = request.form['group_id']
        alarm_time = request.form['alarm_time']
        message = request.form['message']

        cur.execute(
            '''
            INSERT INTO alarms (group_id, alarm_time, message)
            VALUES (?, ?, ?)
            ''',
            (group_id, alarm_time, message)
        )

        conn.commit()

    # Get groups for dropdown
    cur.execute('SELECT * FROM groups_table')
    groups = cur.fetchall()

    # Get alarms list
    cur.execute('''
        SELECT alarms.id,
               groups_table.group_name,
               alarms.alarm_time,
               alarms.message
        FROM alarms
        JOIN groups_table
        ON alarms.group_id = groups_table.id
        ORDER BY alarms.alarm_time ASC
    ''')

    alarms = cur.fetchall()

    conn.close()

    return render_template(
        'alarms.html',
        groups=groups,
        alarms=alarms
    )

# ---------------- ATTENDANCE ----------------

@app.route('/attendance', methods=['GET', 'POST'])
def attendance():

    conn = sqlite3.connect('alarm.db')
    cur = conn.cursor()

    if request.method == 'POST':

        group_id = request.form['group_id']
        member_name = request.form['member_name']
        status = request.form['status']
        date = request.form['date']

        cur.execute('''
            INSERT INTO attendance (group_id, member_name, status, date)
            VALUES (?, ?, ?, ?)
        ''', (group_id, member_name, status, date))

        conn.commit()

    # Get groups for dropdown
    cur.execute('SELECT * FROM groups_table')
    groups = cur.fetchall()

    # Get attendance records
    cur.execute('''
        SELECT attendance.id,
               groups_table.group_name,
               attendance.member_name,
               attendance.status,
               attendance.date
        FROM attendance
        JOIN groups_table
        ON attendance.group_id = groups_table.id
        ORDER BY attendance.id DESC
    ''')

    records = cur.fetchall()

    conn.close()

    return render_template('attendance.html', groups=groups, records=records)



# ---------------- HISTORY ----------------

@app.route('/history')
def history():

    conn = sqlite3.connect('alarm.db')
    cur = conn.cursor()

    cur.execute('''
        SELECT * FROM history
        ORDER BY timestamp DESC
    ''')

    logs = cur.fetchall()

    conn.close()

    return render_template('history.html', logs=logs)






if __name__ == '__main__':

    app.run(

        debug=True

    )
