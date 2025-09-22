from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('UserPage.html')

@app.route('/show_programs/<float:gpa>')
def show_programs(gpa):
    # Query the database for programs with minimum required GPA <= gpa
    programs = ['Program A', 'Program B', 'Program C'] # Dummy data for example purposes
    return render_template('Showuniversityprograms.html', gpa=gpa, programs=programs)

@app.route('/show_offer_time')
def show_offer_time():
    offer_time = 'May 15, 2023 at 2:00 PM' # Dummy data for example purposes
    return render_template('Showoffertime.html', offer_time=offer_time)

@app.route('/show_report')
def show_report():
    report = 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed ac sapien vel nunc ullamcorper lacinia sed in ipsum. Sed auctor tristique urna, sit amet cursus augue laoreet vel. Duis id hendrerit metus, in finibus mauris. Proin in felis magna. Vestibulum lobortis purus sit amet mauris sollicitudin, vitae bibendum eros feugiat. Nullam eget euismod ante, id imperdiet risus. Praesent faucibus, odio nec euismod lobortis, metus nisl elementum mi, eu vestibulum lacus libero eget nibh. Donec vel massa diam. Cras vel elit tellus. Proin at velit malesuada, fermentum mauris sed, venenatis eros. Proin facilisis augue sit amet dapibus pretium. Sed efficitur velit in tortor vestibulum suscipit. Nulla dignissim quis leo ut lacinia. Nullam sollicitudin libero vel risus ullamcorper, at dignissim dolor pharetra.' # Dummy data for example purposes
    return render_template('Showyearlyreport.html', report=report)

if __name__ == '__main__':
    app.run(debug=True)