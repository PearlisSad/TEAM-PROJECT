from flask import Flask, render_template
from sql import configure_db

app = Flask(__name__)
configure_db(app)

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

#if __name__ == '__main__':
#    app.run(debug=True)