from flask_sqlalchemy import SQLAlchemy
print("")

db = SQLAlchemy()

class Bids(db.Model):
    __tablenane__ = "bids"
    id = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey('product.id'), nullable=False)
    user_id = db.Column(db.Integer, nullable=False)
    amount = db.Column(db.Integer, nullable=False)
    product = db.relationship('Product', back_populates='bids')  # Many-to-one relationship


class Product(db.Model):
    __tablename__ = 'product'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    description = db.Column(db.Text, nullable=True)
    bids = db.relationship('Bids', back_populates='product', lazy=True)  # Many-to-one relationship
