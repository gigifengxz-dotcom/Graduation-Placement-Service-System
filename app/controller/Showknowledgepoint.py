from flask import Flask, render_template

app = Flask(__name__)

@app.route('/knowledge_point')
def knowledge_point():
    knowledge_point_content = "这里是知识点的内容"
    return render_template('Showknowledgepoint.html', knowledge_point_content=knowledge_point_content)

@app.route('/user_page')
def user_page():
    return render_template('UserPage.html')

if __name__ == '__main__':
    app.run(debug=True)