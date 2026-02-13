from flask import Flask, redirect, render_template, request, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, current_user, login_required
app = Flask(__name__, static_url_path="/static")
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database1.db'
app.config["SECRET_KEY"] = "superLongSecretStringForCookieManagement"
app.config['UPLOAD_EXTENSIONS'] = ['.gif']

db = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.init_app(app)

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(30), nullable=False)
    password = db.Column(db.String(45), nullable=False)
    name = db.Column(db.String(30), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    solved_problems = db.relationship('Solved', backref='user')

class Solved(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    problem_id = db.Column(db.Integer, nullable=True)

@app.route("/capture_flag", methods=["POST"])
@login_required
def capture_flag():
    solved = Solved.query.filter_by(user_id=current_user.id).first()
    if not solved:
        new_solved = Solved(user_id=current_user.id)
        db.session.add(new_solved)
        db.session.commit()
    return redirect("/winners")

@app.route("/winners")
@login_required
def winners():
    winners = User.query.join(Solved).all()
    return render_template("winner.html", winners=winners)


@login_manager.user_loader
def load_user(uid):
    user = User.query.get(uid)
    return user


@app.route("/")
def index():
    return render_template("home.html")

@login_manager.user_loader
def load_user(uid):
    user = User.query.get(uid)
    return user

@app.route("/login", methods = ["POST","GET"])
def login():
    x = False
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]
        user = User.query.filter_by(username=username).first()
        if user and password == user.password:
            login_user(user)
            return render_template("home.html")
        else:
            x = True
            return render_template("home.html", x = x)
    return render_template("login.html")

@app.route("/create", methods = ["POST","GET"])
def create():
    x = False
    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        username = request.form.get("username")
        password = request.form.get("password")
        u = User(name=name, username=username, age=age, password=password)
        pre = User.query.filter_by(username=username).first()
        if pre:
            x = True
            return render_template("create.html",x=x)
        else:
            db.session.add(u)
            db.session.commit()
            login_user(u)
            return redirect("/")
    return render_template("create.html")


@app.route("/view_all", methods = ["post", "get"])
@login_required
def read():
    user = User.query.all()
    return render_template("read.html",user = user)


@app.route("/update", methods=["GET", "POST"])
@login_required
def update():
    x = False
    if request.method == "POST":
        current_password = request.form.get("current_password")
        password = request.form.get("password")
        if current_password == current_user.password:
            current_user.password = password
            db.session.commit()
            return redirect("/")
        else:
            x = True
            return render_template("update.html", x=x)
    return render_template("update.html")


@app.route("/delete", methods=["GET", "POST"])
@login_required
def delete():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = User.query.filter_by(username=username).first()
        if user and user.password == password:
            db.session.delete(user)
            db.session.commit()
            return redirect("/login")

    return render_template("delete.html")




@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect("/")

#bWFraWFuZG5hdGhhbmFyZXNvZ29vZGF0Y3MyNTAhIQ==

@app.route("/makiandnathanaresogoodatcs250!!")
@login_required
def step1():
    return render_template("step1.html")


@app.route("/12/7/1941")
@login_required
def step2():
    return render_template("step2.html")


#error catcher
@app.errorhandler(404)
def e404(err):
    return("<p> are you lost 404 error </p>")

#error catcher
@app.errorhandler(500)
def e500(err):
    return("<p> are you lost 500 error </p>")
#error catcher
@app.errorhandler(401)
def e500(err):
    return("<p> you dont have creds </p>")

with app.app_context():
    db.create_all()

app.run(debug=True)