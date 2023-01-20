from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
#from sql import configure_db

db = SQLAlchemy()
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'
db.init_app(app)

class Menu(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), unique=True, nullable=False)
    type = db.Column(db.String(80), unique=True, nullable=False)
    price = db.Column(db.String(7), unique=True, nullable=False)
    cals = db.Column(db.String(5), unique=True, nullable=False)
    diet = db.Column(db.String(2), unique=True, nullable=False)

    def __repr__(self):
        return '<Menu %r>' % self.id

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/about/')
def about():
    return render_template('about.html')

@app.route('/menu/')
def menu():
    return render_template('menu.html')

@app.route('/orders/')
def orders():
    return render_template('orders.html')

if __name__ == '__main__':
    app.run(debug=True)