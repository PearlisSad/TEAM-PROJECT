from flask import Blueprint, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
from app.extensions import db
from app.models import Orders,Menu

view_orders = Blueprint('orders', __name__,
                        template_folder='templates', static_folder='static')

def sumPrice(orderdb):
    total = 0
    for order in orderdb:
        total += float(order.menu_price)
    return total

@view_orders.route('/orders/<int:num>/')
def orders(num):
    orderdb = Orders.query.filter_by(table_id=num)
    orderdb = orderdb.filter(Orders.status != 'delivered')

    # count the number of items
    count = orderdb.count()
    # sum of the prices
    total = format(sumPrice(orderdb), '.2f')
    return render_template('orders.html', num=num, orderdb=orderdb, count=count, total=total)
