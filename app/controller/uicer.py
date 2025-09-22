
from flask import Blueprint,render_template, request
from app.models.base import db
from app.models.uicer import UICer

uicerBP = Blueprint('uicer',__name__)

@uicerBP.route('', methods=['GET'])
def add_UICer():
    with db.auto_commit():
        uicer = UICer('testUICerName1','q2000','q2000@mail.uic.edu.hk','password1234','1.9')
        # 数据库的insert操作
        db.session.add(uicer)
    return 'hello student'
    flask.run