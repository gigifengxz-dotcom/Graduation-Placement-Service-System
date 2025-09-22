from flask import Blueprint,render_template, request, jsonify
from app.models.base import db
from app.models.uicer import UICer
from sqlalchemy import or_,and_,all_,any_

userBP = Blueprint('user',__name__)

@userBP.route('/login',methods=['GET','POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html',title='Sample Login',header='Sample Case')
    else:

        accountNo = request.form.get("accountNo")
        _password = request.form.get('password')

        print(accountNo, _password)
        if not all([accountNo, _password]):
            # if any empty return error result
            return jsonify(code=1001, message='Parameter incomplete!')
        
        result = UICer.query.filter(and_(UICer.accountNo == accountNo,UICer._password == _password)).first()
        # tr = TimetableRecord.query.filter(and_(TimetableRecord.tid==tid, TimetableRecord.day == day,TimetableRecord.status!=2)).first()
        #print(result .jsonstr())
        
        if result:
            print(result.accountNo)
            print(result._password)
            return jsonify(code=0, message="Success!")
            #return render_template('success.html',title='Success Login')
        else:
            return jsonify(code=1001, message="Not correct accountNo or password!")
            #return render_template('login.html',title='Sample Login',header='Sample Case')

