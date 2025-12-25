from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# 1. Setup Database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inventory.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# 2. Define the Table (Model)
class Equipment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(50), nullable=False)

# 3. Create Database File (Run this once automatically)
with app.app_context():
    db.create_all()

# 4. Route: Home Page (Show Data)
@app.route('/')
def home():
    # Fetch all items from DB
    all_data = Equipment.query.all()
    return render_template('index.html', equipment=all_data)

# 5. Route: Add Data
@app.route('/add', methods=['POST'])
def add():
    name = request.form.get('name')
    status = request.form.get('status')

    if name: # Basic validation
        new_item = Equipment(name=name, status=status)
        db.session.add(new_item)
        db.session.commit()
    
    return redirect('/')

# 6. Route: Delete Data
@app.route('/delete/<int:id>')
def delete(id):
    item = Equipment.query.get_or_404(id)
    db.session.delete(item)
    db.session.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)