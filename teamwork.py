## import libraries
from app.controller.Searchadmissionrequirements import app


# app = create_app()


if __name__ == '__main__':
    # 启动应用服务器, 使用默认参数, 开启调试模式
    app.run(debug=True,host='127.0.0.1', port=3306)
    # app.run(host='0.0.0.0', port=5001)

