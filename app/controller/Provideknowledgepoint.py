from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/submit_knowledge_point', methods=['POST'])
def submit_knowledge_point():
    project_name = request.form['project_name']
    description = request.form['description']

    # 在这里添加将知识点存储到数据库或其他数据存储位置的代码

    return render_template('UserPage.html')

if __name__ == '__main__':
    app.run()