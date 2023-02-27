from flask import Blueprint, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from app.extensions import db
from app.models import Orders,Menu

view_menu = Blueprint('menu', __name__,
                        template_folder='templates', static_folder='static')


@view_menu.route('/menu/',  methods=['POST', 'GET'])
def menu():
    if request.method == 'POST':
        number = request.form['num']
        return redirect('/menu/' + number)
    else:
        return render_template('table.html')
    
@view_menu.route('/menu/<int:num>/', methods=['POST', 'GET'])
def tableMenu(num):
    foods = Menu.query.filter_by(type='food')
    drinks = Menu.query.filter_by(type='drink')
    return render_template('menu.html', foods=foods, drinks=drinks, num=num)


@view_menu.route('/menu/<int:num>/<int:id>/', methods=['POST', 'GET'])
def menuAdd(num, id):
    if request.method == 'POST':
        order = Menu.query.get(id)
        if order.type == 'food':
            food_edit = request.form['food_edit']
            orders = Orders(table_id=num, menu_item=order.name,
                            menu_price=order.price, edit=food_edit, status='pending')
            db.session.add(orders)
            db.session.commit()
        else:
            drink_edit = request.form['drink_edit']
            orders = Orders(table_id=num, menu_item=order.name,
                            menu_price=order.price, edit=drink_edit, status='pending')
            db.session.add(orders)
            db.session.commit()
        return redirect('/menu/' + str(num))
    else:
        foods = Menu.query.filter_by(type='food')
        drinks = Menu.query.filter_by(type='drink')
        return render_template('menu.html', foods=foods, drinks=drinks, num=num)