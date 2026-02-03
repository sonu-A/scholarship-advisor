from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/results", methods=["POST"])
def results():
    user_input = request.form.get("query")
    return render_template("results.html", user_input=user_input)

if __name__ == "__main__":
    app.run(debug=True)
