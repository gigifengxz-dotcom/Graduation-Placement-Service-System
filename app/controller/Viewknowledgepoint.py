from flask import Flask, render_template, request

app = Flask(__name__)

knowledge_list = ['知识点1', '知识点2', '知识点3']

@app.route('/')
def index():
    return render_template('UserPage.html', knowledge_list=knowledge_list)

@app.route('/view', methods=['POST'])
def view_knowledge():
    selected_knowledge = request.form['knowledge']
    # 在这里根据用户选择的知识点处理相关的逻辑，例如从数据库中查询相关信息并返回给用户。
    return f'您选择了知识点 {selected_knowledge}'

if __name__ == '__main__':
    app.run(debug=True)