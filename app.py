from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    uname = request.form['uname']
    passwrd = request.form['pass']
    if uname == "manthri" and passwrd == "sai":
        return f"Welcome {uname}"
    else:
        return "Invalid credentials"

if __name__ == '__main__':
    app.run(debug=True)



