from flask import Flask, render_template, request

app = Flask(__name__)

# 假设这里的数据是从数据库中获取的
offer_list = ['Offer 1', 'Offer 2', 'Offer 3']

@app.route('/')
def index():
    return render_template('UserPage.html', offer=offer_list)

@app.route('/view_offer_time', methods=['POST'])
def view_offer_time():
    selected_offer = request.form['offer']
# 在这里根据用户选择的 Offer 处理相关的逻辑，例如从数据库中查询相关信息并返回给用户。
    return f'您选择了 {selected_offer}，该 Offer 的时间是......'

if __name__ == '__main__':
    app.run(debug=True)
