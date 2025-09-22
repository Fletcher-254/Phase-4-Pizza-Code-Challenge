from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData
from sqlalchemy.orm import validates, relationship

metadata = MetaData(naming_convention={
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
})

db = SQLAlchemy(metadata=metadata)


class Restaurant(db.Model):
    __tablename__ = 'restaurants'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)
    address = db.Column(db.String)

    # Relationship with RestaurantPizza
    pizzas = relationship("RestaurantPizza", back_populates="restaurant", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "address": self.address,
            "pizzas": [rp.to_dict_basic() for rp in self.pizzas]
        }

    def __repr__(self):
        return f'<Restaurant {self.name}>'


class Pizza(db.Model):
    __tablename__ = 'pizzas'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)
    ingredients = db.Column(db.String)

    # Relationship with RestaurantPizza
    restaurants = relationship("RestaurantPizza", back_populates="pizza", cascade="all, delete-orphan")

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "ingredients": self.ingredients,
            "restaurants": [rp.to_dict_basic() for rp in self.restaurants]
        }

    def __repr__(self):
        return f'<Pizza {self.name}, {self.ingredients}>'


class RestaurantPizza(db.Model):
    __tablename__ = 'restaurant_pizzas'

    id = db.Column(db.Integer, primary_key=True)
    restaurant_id = db.Column(db.Integer, db.ForeignKey('restaurants.id'))
    pizza_id = db.Column(db.Integer, db.ForeignKey('pizzas.id'))
    price = db.Column(db.Integer, nullable=False)

    # Relationships
    restaurant = relationship("Restaurant", back_populates="pizzas")
    pizza = relationship("Pizza", back_populates="restaurants")

    @validates('price')
    def validate_price(self, key, value):
        if value < 0:
            raise ValueError("Price must be positive")
        return value

    # Full dict
    def to_dict(self):
        return {
            "id": self.id,
            "restaurant": self.restaurant.to_dict() if self.restaurant else None,
            "pizza": self.pizza.to_dict() if self.pizza else None,
            "price": self.price
        }

    # Basic dict to avoid recursion
    def to_dict_basic(self):
        return {
            "id": self.id,
            "pizza_id": self.pizza_id,
            "restaurant_id": self.restaurant_id,
            "price": self.price
        }

    def __repr__(self):
        return f'<RestaurantPizza ${self.price}>'
