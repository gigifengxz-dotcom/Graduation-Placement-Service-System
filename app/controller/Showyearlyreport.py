from flask import Flask, render_template

app = Flask(__name__)

@app.route('/yearly_report')
def yearly_report():
    # 获取年度报告数据，这里只是模拟数据
    report = "This is the yearly report for 2022."

    # 渲染模板并将数据传递到HTML中
    return render_template('Showyearlyreport.html', report=report)

if __name__ == '__main__':
    app.run()