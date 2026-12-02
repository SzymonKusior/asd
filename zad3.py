from flask import Flask, render_template, request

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
    
@app.route("/form", methods=["GET", "POST"])
def form():
    error = ""
    if request.method == "POST":
        name = request.form.get("name")
        language = request.form.get("language")
        if name and language:
            return f"Cześć {name}, twój ulubiony język programowania to {language}"
        error = "Podaj dane"
    return render_template("form.html", error=error)


if __name__ == "__main__":
    app.run(debug=True)