from flask import Flask

app = Flask(__name__)

@app.route('/welcome')
def welcome():
    return "<Center><big>Welcome to the Flask app</big></Center>"
if __name__ == '__main__':
    app.run(debug=True)