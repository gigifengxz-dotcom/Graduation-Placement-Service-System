from flask import Flask, render_template

app = Flask(__name__)

@app.route('/show_gpa_range/<program>')
def show_gpa_range(program):
    # TODO: Query database or do some calculations to get the GPA range for the program
    gpa_range = "3.0 - 3.5" # Placeholder value for demo purposes
    return render_template('ShowGPArange.html', program_name=program, gpa_range=gpa_range)