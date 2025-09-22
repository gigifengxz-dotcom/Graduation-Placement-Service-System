from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # 处理登录表单的提交
        username = request.form['username']
        password = request.form['password']
        usertype = request.form['usertype']
        # 在这里添加验证用户信息的代码
    if usertype == 'UICer':
        return redirect(url_for('uicer_home'))
    elif usertype == 'Alumni':
        return redirect(url_for('alumni_home'))
    elif usertype == 'Admin':
        return redirect(url_for('admin_home'))
    # 如果是GET请求，则渲染登录页面
    return render_template('login.html')

@app.route('/uicer_home')
def uicer_home():
    # 渲染UICer的主页
    return "This is UICer's home page"

@app.route('/alumni_home')
def alumni_home():
    # 渲染Alumni的主页
    return "This is Alumni's home page"

@app.route('/admin_home')
def admin_home():
    # 渲染Admin的主页
    return "This is Admin's home page"

if __name__ == '__main__':
    app.run()