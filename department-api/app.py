from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///departments.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
migrate = Migrate(app, db)

class Department(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    location = db.Column(db.String(100), nullable=False)
    head_of_department = db.Column(db.String(100))

@app.route('/departments', methods=['GET'])
def get_departments():
    departments = Department.query.all()
    return jsonify([{
        'id': d.id,
        'name': d.name,
        'location': d.location,
        'head_of_department': d.head_of_department
    } for d in departments])

@app.route('/departments/<int:id>', methods=['GET'])
def get_department(id):
    d = Department.query.get_or_404(id)
    return jsonify({
        'id': d.id,
        'name': d.name,
        'location': d.location,
        'head_of_department': d.head_of_department
    })

@app.route('/departments', methods=['POST'])
def create_department():
    data = request.get_json()
    if not data.get('name') or not data.get('location'):
        return jsonify({'error': 'Name and location are required'}), 400
    dept = Department(
        name=data['name'],
        location=data['location'],
        head_of_department=data.get('head_of_department')
    )
    db.session.add(dept)
    db.session.commit()
    return jsonify({'message': 'Department created', 'id': dept.id}), 201

@app.route('/departments/<int:id>', methods=['PUT'])
def update_department(id):
    dept = Department.query.get_or_404(id)
    data = request.get_json()
    if not data.get('name') or not data.get('location'):
        return jsonify({'error': 'Name and location are required'}), 400
    dept.name = data['name']
    dept.location = data['location']
    dept.head_of_department = data.get('head_of_department')
    db.session.commit()
    return jsonify({'message': 'Department updated'})

@app.route('/departments/<int:id>', methods=['DELETE'])
def delete_department(id):
    dept = Department.query.get_or_404(id)
    db.session.delete(dept)
    db.session.commit()
    return jsonify({'message': 'Department deleted'})

if __name__ == '__main__':
    app.run(debug=True)
