from flask import Flask, render_template

app = Flask(__name__)

@app.route('/show_report')
def show_report():
    # 假设你已经有了报告内容，并且存在一个名为 report 的变量中
    report = "这是一份测试报告。"

    return render_template('Showreport.html', report=report)

if __name__ == '__main__':
    app.run(debug=True)