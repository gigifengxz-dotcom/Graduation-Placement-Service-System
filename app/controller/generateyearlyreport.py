from flask import Flask, render_template, request

app = Flask(__name__)

# 假设这里有一个数据集，用于存储每年获得offer的人数
data = {
'2019': 100,
'2020': 120,
'2021': 150
}

@app.route('/')
def index():
    # 生成可选的年份列表
    years = sorted(data.keys())
    return render_template('generateyearlyreport.html', years=years)

@app.route('/generate_report', methods=['POST'])
def generate_report():
    year = request.form.get('year')
    count = data.get(year, 0)
    return f'Number of students who got offer in {year}: {count}'

if __name__ == '__main__':
    app.run()