from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about():
    return """
    <h1>About This Project</h1>
    <p>Flask application deployed using GitHub Actions CI/CD
    and Microsoft Azure App Service.</p>
    """

if __name__ == "__main__":
    app.run(debug=True)
