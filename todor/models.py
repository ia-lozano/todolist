from todor import db
from sqlalchemy import Integer, String, ForeignKey, Text, Boolean
from sqlalchemy.orm import Mapped, mapped_column, relationship

class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(15), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(nullable=False)

    todos: Mapped[list["Todo"]] = relationship(back_populates="user",
                                               cascade="all, delete-orphan")

    def __init__(self, username, password):
        self.username = username
        self.password = password
    
    def __repr__(self):
        return f"<User: {self.username}>"

class Todo(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    created_by: Mapped[int] = mapped_column(ForeignKey('user.id'), nullable=False)
    title: Mapped[str] = mapped_column(String(100), nullable=False)
    desc: Mapped[str] = mapped_column(Text)
    state: Mapped[bool] = mapped_column(default=False)

    user: Mapped["User"] = relationship(back_populates="todos")

    def __init__(self, created_by, title, desc, state=False):
        self.created_by = created_by
        self.title = title
        self.desc = desc
        self.state = state
    
    def __repr__(self):
        return f'<Todo: {self.title}>'

# Test quey your db
# flask --app todor shell
'''
    Once in the flask shell:
    from todor.models import User, Todo
    from todor import db
    user = User('username', 'password')
    users = User.query.all() -> returns an empty list
    db.session.add(user)
    db.session.commit()
    
    #Re-query
    users = User.query.all()
    users
    User.query.get(1)

    #Ight imma head out
    exit()
'''