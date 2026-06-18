from flask import Flask, request
from flask_mysqldb import MySQL

app = Flask(__name__)

app.config['MYSQL_HOST'] = 'mysql'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'root'
app.config['MYSQL_DB'] = 'notesdb'

mysql = MySQL(app)

@app.route('/')
def home():

    cur = mysql.connection.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS notes(
        id INT AUTO_INCREMENT PRIMARY KEY,
        content VARCHAR(255)
    )
    """)

    mysql.connection.commit()

    cur.execute("SELECT * FROM notes")
    notes = cur.fetchall()

    output = "<h1>My Notes</h1>"

    for note in notes:
        output += f"<p>{note[0]} : {note[1]}</p>"

    output += """
    <form action="/add" method="post">
        <input type="text" name="note">
        <button type="submit">Add Note</button>
    </form>
    """

    return output


@app.route('/add', methods=['POST'])
def add_note():

    note = request.form['note']

    cur = mysql.connection.cursor()

    cur.execute(
        "INSERT INTO notes(content) VALUES(%s)",
        (note,)
    )

    mysql.connection.commit()

    return "Note Added Successfully <br><a href='/'>Go Back</a>"


app.run(host="0.0.0.0", port=5000)
