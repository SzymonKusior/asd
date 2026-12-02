from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "Strona główna"

@app.route("/about")
def about():
    return "Strona informacyjna"

@app.route("/contact")
def contact():
    return "Strona kontaktowa"

@app.route("/hello/<name>")
def name(name):
    return f"Cześć {name}"
    

if __name__ == "__main__":
    app.run(debug=True)