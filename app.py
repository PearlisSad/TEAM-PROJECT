from flask import Flask, render_template, request, redirect, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_required, logout_user, login_user
import hashlib as h
from datetime import datetime, timedelta

# from sql import configure_db
# ------------------------------------------------------------------------------

db = SQLAlchemy()
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.secret_key = 'super secret key'

login_manager = LoginManager()
login_manager.init_app(app)

db.init_app(app)


# for menu table
# ------------------------------------------------------------------------------

# For the food menu table
class Menu(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    type = db.Column(db.String(80), nullable=False)
    price = db.Column(db.Integer, nullable=False)
    cals = db.Column(db.String(5), nullable=False)
    diet = db.Column(db.String(10))
    soldout = db.Column(db.String(10), nullable=False)


class Admin_User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)

    type = db.Column(db.String(20), unique=True, nullable=False)

    username = db.Column(db.String(20), unique=True, nullable=False)

    password = db.Column(db.String(50), unique=True, nullable=False)

# For the orders table


class Orders(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    table_id = db.Column(db.Integer)
    menu_item = db.Column(db.String(80), nullable=False)
    menu_price = db.Column(db.String(7), nullable=False)
    edit = db.Column(db.String(80))
    status = db.Column(db.String(80))
    order_time = db.Column(db.DateTime, default=datetime.utcnow().replace(microsecond=0))
    delivery_time = db.Column(db.DateTime)

# After the order is complete, it will be moved to the archive table.


class Orders_archive(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    table_id = db.Column(db.Integer)
    menu_item = db.Column(db.String(80), nullable=False)
    menu_price = db.Column(db.String(7), nullable=False)
    edit = db.Column(db.String(80))
    status = db.Column(db.String(80))
    order_time = db.Column(db.DateTime, default=datetime.utcnow().replace(microsecond=0))
    delivery_time = db.Column(db.DateTime)


def __repr__(self):
    return '<Menu %r>' % self.id


# defines
# ------------------------------------------------------------------------------

# for resetting the datbase context
def ResetDatabase():
    with app.app_context():
        db.drop_all()
        db.create_all()

# for loading user


@login_manager.user_loader
def load_user(user_id):
    return Admin_User.query.get(int(user_id))

# for hashing


def hash(input):
    b = bytearray()
    b.extend(map(ord, input))
    return h.sha3_256(b).hexdigest()

# for timeout


@app.before_request
def make_session_permanent():
    session.permanent = True
    app.permanent_session_lifetime = timedelta(minutes=30)

# routes customer-html
# ------------------------------------------------------------------------------


@app.route('/', methods=['GET'])
def home():
    return render_template('home.html')


@app.route('/about/')
def about():
    return render_template('about.html')


@app.route('/menu/',  methods=['POST', 'GET'])
def menu():
    if request.method == 'POST':
        number = request.form['num']
        return redirect('/menu/' + number)
    else:
        return render_template('table.html')

# Menu for customers
# ------------------------------------------------------------------------------


@app.route('/menu/<int:num>/', methods=['POST', 'GET'])
def tableMenu(num):
    foods = Menu.query.filter_by(type='food')
    drinks = Menu.query.filter_by(type='drink')
    return render_template('menu.html', foods=foods, drinks=drinks, num=num)


@app.route('/menu/<int:num>/<int:id>/', methods=['POST', 'GET'])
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



@app.route('/orders/<int:num>/')
def orders(num):
    orderdb = Orders.query.filter_by(table_id=num)

    # count the number of items
    count = Orders.query.filter_by(table_id=num).count()
    # sum of the prices
    total = format(sumPrice(orderdb), '.2f')
    return render_template('orders.html', num=num, orderdb=orderdb, count=count, total=total)



def sumPrice(orderdb):
    total = 0
    for order in orderdb:
        total += float(order.menu_price)
    return total

@app.route('/delete/<int:number>/<int:id>/')
def delete(number, id):
    order_to_delete = Orders.query.get(id)
    db.session.delete(order_to_delete)
    db.session.commit()

    return redirect('/orders/' + str(number))


@app.route('/paid/<int:num>/')
def paid(num):
    orderdb = Orders.query.filter_by(id=num).first()
    orderdb.status = "paid"
    db.session.commit()

    return redirect('/status-waiter/')


@app.route('/cancel/<int:num>/')
def cancel(num):
    orderdb = Orders.query.filter_by(id=num).first()
    db.session.delete(orderdb)
    db.session.commit()

    return redirect('/status-waiter/')


@app.route('/cook/<int:num>/')
def cook(num):
    orderdb = Orders.query.filter_by(id=num).first()
    orderdb.status = "ready"
    db.session.commit()

    return redirect('/status-kitchen/')


@app.route('/delivered/<int:num>/')
def delivered(num):
    orderdb = Orders.query.filter_by(id=num).first()
    orderdb.status = "delivered"
    db.session.commit()
    return redirect('/status-waiter/')

# html admin-login
# ------------------------------------------------------------------------------


@app.route('/login/', methods=['POST', 'GET'])
def login():

    if request.method == 'POST':  # START OF PASSWORD HANDLING SECTION
        request_username = request.form['username']
        request_password = request.form['password']
        request_password = hash(request_password)

        # Finding the request_username information for query
        user = Admin_User.query.filter_by(username=request_username).first()

        type = user.type
        uname = user.username
        pword = user.password

        if type == 'waiter':    # Scanner for type of staff member

            if request_username == uname and request_password == pword:
                login_user(user)
                return redirect('/status-waiter/')

            else:
                return 'error logging in (error code:1)'

        elif type == 'kitchen':

            if request_username == uname and request_password == pword:
                login_user(user)
                return render_template('status-kitchen.html')
            else:
                return 'error logging in (error code:2)'

        else:
            return 'no such type of user'

    else:
        return render_template('login-admin.html')


@app.route('/logout/')
@login_required
def logout():
    logout_user()
    return redirect('/')

@app.route('/status-waiter/')
@login_required
def statuswaitermenu():
    pending = Orders.query.filter_by(status="pending")
    ready = Orders.query.filter_by(status="ready")
    return render_template("status-waiter.html", pending=pending, ready=ready)

@app.route('/status-waiter-inner/')
@login_required
def statuswaiterinner():
    pending = Orders.query.filter_by(status="pending")
    ready = Orders.query.filter_by(status="ready")
    return render_template("status-waiter-inner.html", pending=pending, ready=ready)


@app.route('/status-waiter-payment/')
@login_required
def statuswaiterpayment():
    orderdb = Orders.query.filter_by(status="pending")

    return render_template("status-waiter-payment.html", orderdb=orderdb)

@app.route('/status-waiter-deliver/')
@login_required
def statuswaiterdeliver():
    orderdb = Orders.query.filter_by(status="ready")
    # Mirgating the completed order from Orders to Orders_archive
    try:
        orders_delivered = Orders.query.filter_by(status="delivered").first()
        first_Orders_archive = Orders_archive(id=orders_delivered.id, table_id=orders_delivered.table_id, menu_item=orders_delivered.menu_item, menu_price=orders_delivered.menu_price, edit=orders_delivered.edit, status=orders_delivered.status, order_time=orders_delivered.order_time, delivery_time = orders_delivered.delivery_time)
        db.session.add(first_Orders_archive)
        db.session.delete(orders_delivered)
        db.session.commit()
    except:
        return render_template("status-waiter-deliver.html", orderdb=orderdb)
    
        
    return render_template("status-waiter-deliver.html", orderdb=orderdb)


@app.route('/status-kitchen/')
@login_required
def statuskitchen():
    orderdb = Orders.query.filter_by(status="paid")
    return render_template('status-kitchen.html', orderdb=orderdb)

@app.route('/status-kitchen-inner/')
@login_required
def statuskitcheninner():
    orderdb = Orders.query.filter_by(status="paid")
    return render_template('status-kitchen-inner.html', orderdb=orderdb)

@app.route('/edit-menu/')
@login_required
def editmenu():
    foods = Menu.query.filter_by(type='food')
    drinks = Menu.query.filter_by(type='drink')
    return render_template('edit-menu.html', foods=foods, drinks=drinks)

@app.route('/edit-menu/delete/<int:id>/', methods=['POST'])
@login_required
def editmenu_delete(id):
    item_to_delete = Menu.query.get(id)
    db.session.delete(item_to_delete)
    db.session.commit()

    return redirect('/edit-menu/')

@app.route('/edit-menu/soldout/<int:id>/',methods=['POST'])
@login_required
def editmenu_soldout(id):
    menudb = Menu.query.get(id)
    menudb.soldout = "true"
    db.session.commit()

    return redirect('/edit-menu/')


@app.route('/edit-menu/add/', methods=['POST'])
@login_required
def editmenu_add():
    item_name = request.form['item_name']
    item_type = request.form['type']
    item_price = request.form['price']
    item_calories = request.form['calories']
    item_diet = ""

    if request.form.get('vegan'):
        item_diet += "Ve, "
    if request.form.get('alcohol'):
        item_diet += "18+"

    item = Menu(name = item_name, type = item_type, price = item_price, cals = item_calories, diet = item_diet, soldout="false")
    db.session.add(item)
    db.session.commit()

    return redirect('/edit-menu/')

# ------------------------------------------------------------------------------


if __name__ == '__main__':
    app.run(debug=True)
