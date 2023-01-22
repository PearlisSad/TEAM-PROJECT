from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
#from sql import configure_db

db = SQLAlchemy()
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
db.init_app(app)

class Menu(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    type = db.Column(db.String(80), nullable=False)
    price = db.Column(db.String(7), nullable=False)
    cals = db.Column(db.String(5), nullable=False)
    diet = db.Column(db.String(10))

    def __repr__(self):
        return '<Menu %r>' % self.id

def ResetDatabase():
    with app.app_context():
        db.drop_all()
        db.create_all()

def Store():
    with app.app_context():
        item = Menu(name = "hamburger", type = "food", price = "9.65", cals = "678", diet = "V")
        db.session.add(item)
        db.session.commit()


@app.route('/', methods=['GET'])
def home():
    return render_template('home.html')

@app.route('/about/')
def about():
    return render_template('about.html')

@app.route('/menu/')
def menu():
    items = Menu.query.all()
    return render_template('menu.html', items=items)

@app.route('/orders/')
def orders():
    return render_template('orders.html')

if __name__ == '__main__':
    app.run(debug=True)