from flask import Flask, render_template

app = Flask(__name__)

@app.route('/programs/<float:gpa>')
def show_programs(gpa):
    # 模拟根据 GPA 显示大学项目的功能
    if gpa < 3.0:
        programs = ['Program A', 'Program B']
    else:
        programs = ['Program C', 'Program D', 'Program E']

        # 渲染 HTML 模板，传递 GPA 和项目列表
    return render_template('Showuniversityprograms.html', gpa=gpa, programs=programs)