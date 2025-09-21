from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>My Basic Details</h1>
    <p><b>Name:</b> Alvin Jegan</p>
    <p><b>Role:</b> IT Engineer</p>
    <p><b>Email:</b> alvin@email.com</p>
    """
