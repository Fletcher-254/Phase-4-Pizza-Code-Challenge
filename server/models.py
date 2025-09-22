from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Restaurant(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80))
    address = db.Column(db.String(200))

    def to_dict(self):
        return {"id": self.id, "name": self.name, "address": self.address}

class Pizza(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80))
    ingredients = db.Column(db.String(200))

    def to_dict(self):
        return {"id": self.id, "name": self.name, "ingredients": self.ingredients}

class RestaurantPizza(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    price = db.Column(db.Integer)
    pizza_id = db.Column(db.Integer, db.ForeignKey('pizza.id'))
    restaurant_id = db.Column(db.Integer, db.ForeignKey('restaurant.id'))

    def __init__(self, price, pizza_id, restaurant_id):
        if not (1 <= price <= 30):
            raise ValueError("Price must be between 1 and 30")
        self.price = price
        self.pizza_id = pizza_id
        self.restaurant_id = restaurant_id

    def to_dict(self):
        return {"id": self.id, "price": self.price, "pizza_id": self.pizza_id, "restaurant_id": self.restaurant_id}
