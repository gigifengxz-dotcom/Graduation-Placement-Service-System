from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("UserPage.html")

@app.route("/search_gpa")
def search_gpa():
    return render_template("SearchGPA.html")

@app.route("/search_college")
def search_college():
    universities = [("University of California, Berkeley"),
    ("University of California, Los Angeles"),
    ("University of California, San Diego"),
    ("University of California, Davis"),
    ("University of California, Santa Barbara"),
    ("University of California, Irvine")]
    return render_template("Searchcollegeoruniversity.html", universities=universities)

@app.route("/results", methods=["POST"])
def results():
    if request.method == "POST":
        gpa = request.form["gpa"]
        college = request.form["college"]
        return render_template("Showreport.html", gpa=gpa, college=college)

    if __name__ == "__main__":
        app.run(debug=True)