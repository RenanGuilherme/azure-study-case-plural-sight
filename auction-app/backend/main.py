from flask import Flask, jsonify, request
from flask_cors import CORS, cross_origin
from myapp.config import Config
from myapp.models import db
from myapp.models import Bids, Product

app = Flask(__name__)
CORS(app)
myconfig = Config()
app.config['SQLALCHEMY_DATABASE_URI'] = f"mysql+pymysql://{myconfig.user}:{myconfig.passwd}@{myconfig.db_host}:{myconfig.db_port}/auctiondb"
print(app.config['SQLALCHEMY_DATABASE_URI'])

db.init_app(app)

@app.route('/api/products', methods=['GET'])
def get_products():
    products = Product.query.filter_by().all()
    product_list = [
        {
            'id': product.id,
            'name': product.name,
        } for product in products
    ]
    return jsonify(product_list)


@app.route('/api/products/<int:product_id>/bids', methods=['GET'])
def get_bids_for_product(product_id):
    # Retrieve the bids
    bids = Bids.query.filter_by(product_id=product_id).all()

    # Convert the bids to a dictionary for easy JSON serialization
    bid_list = [
        {
            'bid_id': bid.id,
            'user_id': bid.user_id,
            'amount': bid.amount,
            'product_id': bid.product_id
        } for bid in bids
    ]
    return bid_list
    # Decided to return raw list for front-end usage.
    return jsonify({'bids': bid_list})


@app.route('/api/products/<int:product_id>/details', methods=['GET'])
def get_product(product_id):
    products = Product.query.filter_by(id=product_id).all()

    product_list = [
        {
            'id': product.id,
            'user_id': product.name,
            'description': product.description,
        } for product in products
    ]

    res = jsonify({'products': product_list})
    res.headers.add('Access-Control-Allow-Origin', '*')
    return res

if __name__ == '__main__':
    app.run(host="0.0.0.0", debug=True)
