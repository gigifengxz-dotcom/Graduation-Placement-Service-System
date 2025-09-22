from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

@app.route('/change_password', methods=['GET', 'POST'])
def change_password():
    if request.method == 'POST':
     # 处理修改密码表单的提交
     original_password = request.form['original_password']
     new_password = request.form['new_password']
     confirm_password = request.form['confirm_password']
     # 在这里添加修改密码的代码
     return redirect(url_for('  UserPage'))
    # 如果是GET请求，则渲染修改密码页面
    return render_template('ChangePassword.html')

@app.route('/user_page')
def user_page():
    #   渲染用户主页
    return render_template('UserPage.html')

    if __name__ == '__main__':
        app.run()