from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_required, logout_user, login_user
from cryptography.fernet import Fernet
import hashlib as h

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

class Menu(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    type = db.Column(db.String(80), nullable=False)
    price = db.Column(db.String(7), nullable=False)
    cals = db.Column(db.String(5), nullable=False)
    diet = db.Column(db.String(10))


class Admin_User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)

    username = db.Column(db.String(20), unique=True, nullable=False)

    password = db.Column(db.String(50), unique=True, nullable=False)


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


# encryption settings

def load_key():
    return open("key.key", "rb").read()

#write_key() 
key = load_key()
f = Fernet(key)

def hash(input):
    b = bytearray()
    b.extend(map(ord, input))
    return h.sha3_256(b).hexdigest()

# routes customer-html
# ------------------------------------------------------------------------------


@app.route('/', methods=['GET'])
def home():
    return render_template('home.html')


@app.route('/about/')
def about():
    return render_template('about.html')


@app.route('/menu/')
def menu():
    foods = Menu.query.filter_by(type='food')
    drinks = Menu.query.filter_by(type='drink')
    return render_template('menu.html', foods=foods, drinks=drinks)


@app.route('/orders/')
def orders():
    return render_template('orders.html')

# html admin-login
# ------------------------------------------------------------------------------


@app.route('/login/', methods=['POST', 'GET'])
def login():
    
    user = Admin_User.query.filter_by(username='waiter').first()
    uname = user.username
    pword = user.password
   
    if request.method == 'POST' :                 #START OF PASSWORD HANDLING SECTION
        username = request.form['username']
        password = request.form['password']
        password = hash(password)
        
        if username == uname and password == pword:
            login_user(user)
            return render_template('status-admin.html')
        
        else:
            return 'error logging in'
        
    else:
        return render_template('login-admin.html')
 
@app.route('/logout/')
@login_required
def logout():
    logout_user()
    return render_template('logout-admin.html')


@app.route('/status-admin/')
@login_required
def adminhome():
    return render_template('status-admin.html')

# ------------------------------------------------------------------------------


if __name__ == '__main__':
    app.run(debug=True)
