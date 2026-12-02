from flask import Flask, render_template

app = Flask(__name__)


users = [{"name": "Anna", "age": 22},
         {"name": "Bartek", "age": 19},
         {"name": "Maciek", "age": 15},
         {"name": "Kasia", "age": 25}
        ]

@app.route("/")
def index():
    return render_template("users.html", users=users)

@app.route("/adults")
def adults():
    adults = [user for user in users if user["age"] >= 18]
    return render_template("users.html", users=adults)

@app.route("/api/user/<name>")
def api(name):
    for user in users:
        if user["name"].lower() == name.lower():
            return (user.json())
    return ({"error": "User not found"}).json()

if __name__ == "__main__":
    app.run(debug=True)