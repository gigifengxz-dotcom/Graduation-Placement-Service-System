from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/search_gpa', methods=['GET'])
def search_gpa():
        gpa = request.args.get('gpa')
        # 在此处添加处理搜索请求的代码，例如从数据库中检索符合条件的记录
        # 返回结果以方便在模板中显示
        results = [('John Doe', 3.8), ('Jane Doe', 3.9), ('Bob Smith', 3.7)]
        return render_template('SearchGPA.html', results=results)

if __name__ == '__main__':
    app.run()