from flask import Blueprint, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

view_menu = Blueprint('menu', __name__,
                        template_folder='templates', static_folder='static')


@view_menu.route('/menu/',  methods=['POST', 'GET'])
def menu():
    if request.method == 'POST':
        number = request.form['num']
        return redirect('/menu/' + number)
    else:
        return render_template('table.html')