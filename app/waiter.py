from flask import Blueprint, render_template, request, redirect
from app.models import Orders,Waiter_calling, Orders_archive
from app.login import login_required
from app.extensions import db

waiter = Blueprint('waiter', __name__,
                        template_folder='templates', static_folder='static')

@waiter.route('/status-waiter/')
@login_required
def statuswaitermenu():
    return render_template("status-waiter.html")

@waiter.route('/status-waiter-inner/')
@login_required
def statuswaiterinner():
    pending = Orders.query.filter_by(status="pending")
    ready = Orders.query.filter_by(status="ready")
    tableStatus = Waiter_calling.query.filter_by(waiterCalled="Called")
    try:
        orders_delivered = Orders.query.filter_by(status="delivered").first()
        first_Orders_archive = Orders_archive(id=orders_delivered.id, table_id=orders_delivered.table_id, menu_item=orders_delivered.menu_item, menu_price=orders_delivered.menu_price, edit=orders_delivered.edit, status=orders_delivered.status, order_time=orders_delivered.order_time, delivery_time = orders_delivered.delivery_time)
        db.session.add(first_Orders_archive)
        db.session.delete(orders_delivered)
        db.session.commit()
    except:
        return render_template("status-waiter-inner.html", orders_delivered=orders_delivered, pending=pending, ready=ready, tableStatus=tableStatus)
    
    return render_template("status-waiter-inner.html", pending=pending, ready=ready, tableStatus=tableStatus)