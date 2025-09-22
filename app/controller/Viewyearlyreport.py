from flask import Flask,render_template, request

app = Flask(__name__)
@app.route('/viewyearlyreport', methods=['GET', 'POST'])
def view_yearly_report():
    years = [2020, 2021, 2022] # 假设这是你要展示的年份数据
    if request.method == 'POST':
        year = request.form['yearofreport']
        # 在这里，你需要编写生成年度报告的代码
        # 并且渲染生成报告的页面（比如generateyearlyreport.html）
        # 如果生成报告成功，则返回生成报告的页面
        return render_template('generateyearlyreport.html', year=year)
    else:
        return render_template('Viewyearlyreport.html', years=years)