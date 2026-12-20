from datetime import datetime, timezone

from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from extensions import db, login_manager


def utc_now():
    return datetime.now(timezone.utc)

# Пользователи сайта.короче первая таблица данных.
class User(UserMixin, db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=utc_now)

    favorites = db.relationship(
        "Favorite", backref="user", cascade="all, delete-orphan"
    )

    def set_password(self, password: str) -> None:
        self.password_hash = generate_password_hash(password)

    def check_password(self, password: str) -> bool:
        return check_password_hash(self.password_hash, password)

# Категории достопримечательностей (Природные, Исторические, Архитектурные) 2 таблица.
class Category(db.Model):
    __tablename__ = "categories"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    slug = db.Column(db.String(30), unique=True, nullable=False)

    attractions = db.relationship("Attraction", backref="category")

# Достопримечательности Крыма таблица 3
class Attraction(db.Model):
    __tablename__ = "attractions"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    region = db.Column(db.String(80), nullable=False)
    access_type = db.Column(db.String(30), nullable=False)
    work_hours = db.Column(db.String(100), nullable=False)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    wiki_title = db.Column(db.String(150), nullable=True)
    keywords = db.Column(db.String(300), nullable=True)
    short_description = db.Column(db.Text, nullable=False)
    category_id = db.Column(
        db.Integer, db.ForeignKey("categories.id"), nullable=False
    )

    favorites = db.relationship(
        "Favorite", backref="attraction", cascade="all, delete-orphan"
    )
    views = db.relationship(
        "PageView", backref="attraction", cascade="all, delete-orphan"
    )

# Избранное таблица 4
class Favorite(db.Model):
    __tablename__ = "favorites"

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    attraction_id = db.Column(
        db.Integer, db.ForeignKey("attractions.id"), nullable=False
    )
    created_at = db.Column(db.DateTime, default=utc_now)

    __table_args__ = (
        db.UniqueConstraint("user_id", "attraction_id", name="uq_user_favorite"),
    )

# История просмотров страниц таблица 5
class PageView(db.Model):
    __tablename__ = "page_views"

    id = db.Column(db.Integer, primary_key=True)
    attraction_id = db.Column(
        db.Integer, db.ForeignKey("attractions.id"), nullable=False
    )
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    viewed_at = db.Column(db.DateTime, default=utc_now)


@login_manager.user_loader
def load_user(user_id: str):
    return db.session.get(User, int(user_id))