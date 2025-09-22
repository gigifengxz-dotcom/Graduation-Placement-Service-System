from flask import Flask,render_template

app = Flask(__name__)

@app.route('/show_offer_time')
def show_offer_time():
    offer_time = "September 1, 2023"
    return render_template('Showoffertime.html', offer_time=offer_time)