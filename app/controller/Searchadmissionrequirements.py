import os
import pymysql

from flask import Flask, render_template, request

db = pymysql.connect(host='127.0.0.1',user='root',port=3306,password=' ',database='GPSdatabase')
cur = db.cursor()
app = Flask(__name__, template_folder=os.path.join(os.getcwd(), "app/templates"))

@app.route('/')
def index():

    return render_template("UserPage.html")

@app.route('/SearchGPA')
def search_gpa():
    gpa = request.args.get("gpa")
    if gpa:
        sql = f'select u_name from program where GPA>= {float(gpa)}'
        cur.execute(sql)
        kwargs = {
            "programs": list(cur.fetchall())
        }
        return render_template("Showuniversityprograms.html", **kwargs)
# 处理搜索 GPA 页面请求
# 这里可以添加相应的代码来处理搜索 GPA 的请求
    return render_template('SearchGPA.html')

@app.route('/search_college')
def search_college():
    # 处理搜索大学页面请求
    # 这里可以添加相应的代码来处理搜索大学的请求
    university = request.args.get("university")

    if university:
        sql = 'select GPA from program where u_name=' + f"'{university}'"
        cur.execute(sql)
        kwargs = {
            "gpa_range": cur.fetchall()[0][0]
        }
        return render_template('ShowGPArange.html', **kwargs)


    sql = 'select u_name from program where GPA>= 0'
    cur.execute(sql)
    kwargs = {
        "universities": list(cur.fetchall())
    }
    return render_template('Searchcollegeoruniversity.html', **kwargs)


# 假设这里有一个数据集，用于存储每年获得offer的人数
data = {
'2019': 100,
'2020': 120,
'2021': 150
}

@app.route('/generateyearlyreport')
def generateyearlyreport():
    # 生成可选的年份列表
    years = sorted(data.keys())
    return render_template('generateyearlyreport.html', years=years)

@app.route('/generate_report', methods=['POST'])
def generate_report():
    year = request.form.get('year')
    sql = f"select distinct university_name,program,count(*) as ct1 from offers where year(dt)={year} group by university_name,program"
    cur.execute(sql)
    return render_template('Showreport.html',data = cur.fetchall())


@app.route('/provideknowledgepoint')
def provideknowledgepoint():
    return render_template('Provideknowledgepoint.html')


@app.route('/submit_knowledge_point', methods=['POST'])
def submit_knowledge_point():
    project_name = request.form['project_name']
    description = request.form['description']
    sql = "select k_point from offer_KP where program=" + f"'{project_name}'"
    cur.execute(sql)
    return render_template('Showknowledgepoint.html',knowledge_point_content=cur.fetchall())





@app.route('/viewyearlyreport', methods=['GET', 'POST'])
def view_yearly_report():
    years = [2019, 2020, 2021, 2022] # 假设这是你要展示的年份数据
    if request.method == 'POST':
        year = request.form['year']
        # 在这里，你需要编写生成年度报告的代码
        # 并且渲染生成报告的页面（比如generateyearlyreport.html）
        # 如果生成报告成功，则返回生成报告的页面
        sql = "select distinct university_name,program,avg(GPA) as aGPA from offers where year(dt)=" + f"'{year}'" + "group by university_name,program"
        cur.execute(sql)
        res = cur.fetchall()
        data =list(res) if len(res) > 0 else [["-", "-", 0]]
        print(data)
        return render_template('Showyealyreport.html', data = data)
    else:
        return render_template('Viewyealyreport.html', years=years)


@app.route('/viewoffertime', methods=['GET', 'POST'])
def viewoffertime():
    if request.method == 'POST':
        selected_offer = request.form['offer']
        sql = "select university_name,program,dt from offers where program="+ f"'{selected_offer}'"
        cur.execute(sql)
        return render_template("Showoffertime.html", offer_time=cur.fetchall()[0][2])
    else:
        sql = "select program from offers"
        cur.execute(sql)
        return render_template('Viewoffertime.html', offer=cur.fetchall())


if __name__ == '__main__':
    app.run(debug=True)

