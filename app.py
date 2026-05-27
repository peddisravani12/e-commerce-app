from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///store.db'

db = SQLAlchemy(app)

class Product(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    name = db.Column(
        db.String(100)
    )

    price = db.Column(
        db.Integer
    )

with app.app_context():
    db.create_all()

@app.route('/products', methods=['GET'])

def get_products():

    products = Product.query.all()

    result = []

    for p in products:

        result.append({

            "id": p.id,

            "name": p.name,

            "price": p.price

        })

    return jsonify(result)

@app.route('/products', methods=['POST'])

def add_product():

    data = request.get_json()

    product = Product(

        name=data["name"],

        price=int(data["price"])

    )

    db.session.add(product)

    db.session.commit()

    return jsonify({
        "message":"Added"
    })

if __name__=="__main__":

    app.run(debug=True)