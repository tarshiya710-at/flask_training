from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask import Flask,render_template

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] ='sqlite:///project.db'
db=SQLAlchemy(app)

class User(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(20))
    role=db.Column(db.String(20))
    email=db.Column(db.String(10))

@app.route("/")
def home():
    return "<p>Hello World </p>"

@app.route("/add")
def add():

    admin=User(name="arshiya",role="admin",email="admin@gmail.com")#obj needs to be added created
    db.session.add(admin) #to upload  obj(data) 
    db.session.commit()

    
    return"<p>data added</p>"

@app.route("/fetch")

# def fetch():
#    users=User.query.all() #to fetch data from db
#    print(users)
#    for user in users:
#     return"<p>data shown !</p>"

@app.route("/show/<int:id>")
def show(id):
    users=User.query.filter_by(id).first()
    

    return f"<p>{users.name}</p>"

@app.route("/update/<email>")

def update(email):
    user=User.query.get(1)
    user.email=email
    db.session.commit()

    return f"<p>{user.name}---- update has been done</p>"

@app.route("/delete/<int:id>")

def delete(id):
    user=User.query.get(id)
    db.session.delete(user)
    db.session.commit()

    return f"<p>{user.name} is removed with {user.id}</p>"

@app.route("/show_all")
def show_all():
    Users=User.query.all()
    return render_template("index.html",users=Users)

@app.route("/show_f")
def show_f():
    Users=User.query.filter(User.email.like("%gmail.com")).all()
    return render_template("index.html",users=Users)


if __name__ == "__main__":

    with app.app_context():
        db.create_all()

    app.run(debug=True)
