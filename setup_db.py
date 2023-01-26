from app import *

ResetDatabase()

# Database context
#------------------------------------------------------------------------------

with app.app_context():
    item = Menu(name = "6oz Beef Burger", type = "food", price = "10.65", cals = "774", diet = "")
    item1 = Menu(name = "Vegan Burger", type = "food", price = "9.05", cals = "678", diet = "Ve")
    item2 = Menu(name = "Chicken Club Sandwitch", type = "food", price = "7.65", cals = "728", diet = "")
    item3 = Menu(name = "Peroni Beer", type = "drink", price = "5.25", cals = "112", diet = "Ve, 18+")
    db.session.add(item)
    db.session.add(item1)
    db.session.add(item2)
    db.session.add(item3)
    
    wpassword = "password"
    wpassword = wpassword.encode()
    User1 = Admin_User(username= "waiter", password = f.encrypt(wpassword))
    db.session.add(User1)
    db.session.commit()
    
#------------------------------------------------------------------------------
