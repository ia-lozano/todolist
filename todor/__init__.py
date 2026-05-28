#Basic configurations
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase

#Create SQLAlchemy extension
class Base(DeclarativeBase):
    pass
db = SQLAlchemy(model_class=Base)

#Instantiating app
def create_app():
    app = Flask(__name__)

    #Project config
    app.config.from_mapping(
        DEBUG = True,
        SECRET_KEY = 'dev',
        #'sqlite:///[db NAME].db'
        SQLALCHEMY_DATABASE_URI = 'sqlite:///todolist.db'
    )
    db.init_app(app)

    #Migrate models
    from . import models #put this below the creation of db to avoid circular import
    # Test quey your db
    # flask --app todor shell

    #Register Blueprint
    from . import todo
    app.register_blueprint(todo.bp)
    from . import auth
    app.register_blueprint(auth.bp)

    @app.route('/')
    def index():
        return render_template('index.html')
    
    #Create SQL tables
    with app.app_context():
        db.create_all()

    return app

