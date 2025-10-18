from flask import Flask, request, jsonify, render_template,redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate




app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inventory.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Models
class Category(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(200))
    products = db.relationship(
        'Product',
        backref='category',
        lazy=True,
        cascade='all, delete-orphan'
    )

class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'), nullable=False)

# Create DB
migrate = Migrate(app, db)

# Category Routes
@app.route('/categories')
def list_categories():
    categories = Category.query.all()
    return render_template('categories.html', categories=categories)


@app.route('/categories/add', methods=['GET', 'POST'])
def add_category():
    if request.method == 'POST':
        name = request.form['name']
        description = request.form['description']
        new_cat = Category(name=name, description=description)
        db.session.add(new_cat)
        db.session.commit()
        return redirect(url_for('list_categories'))
    return render_template('add_category.html')

@app.route('/categories/update/<int:id>', methods=['GET', 'POST'])
def update_category(id):
    category = Category.query.get_or_404(id)
    if request.method == 'POST':
        category.name = request.form['name']
        category.description = request.form['description']
        db.session.commit()
        return redirect(url_for('list_categories'))
    return render_template('update_category.html', category=category)

@app.route('/categories/delete/<int:id>')
def delete_category(id):
    category = Category.query.get_or_404(id)
    db.session.delete(category)
    db.session.commit()
    return redirect(url_for('list_categories'))

# Product Routes
@app.route('/products')
def list_products():
    products = Product.query.all()
    return render_template('products.html', products=products)

@app.route('/products/add', methods=['GET', 'POST'])
def add_product():
    categories = Category.query.all()
    if request.method == 'POST':
        name = request.form['name']
        price = float(request.form['price'])
        stock = int(request.form['stock'])
        category_id = int(request.form['category_id'])
        new_prod = Product(name=name, price=price, stock=stock, category_id=category_id)
        db.session.add(new_prod)
        db.session.commit()
        return redirect(url_for('list_products'))
    return render_template('add_product.html', categories=categories)

@app.route('/products/update/<int:id>', methods=['GET', 'POST'])
def update_product(id):
    product = Product.query.get_or_404(id)
    categories = Category.query.all()
    if request.method == 'POST':
        product.name = request.form['name']
        product.price = float(request.form['price'])
        product.stock = int(request.form['stock'])
        product.category_id = int(request.form['category_id'])
        db.session.commit()
        return redirect(url_for('list_products'))
    return render_template('update_product.html', product=product, categories=categories)

@app.route('/products/delete/<int:id>')
def delete_product(id):
    product = Product.query.get_or_404(id)
    db.session.delete(product)
    db.session.commit()
    return redirect(url_for('list_products'))

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
