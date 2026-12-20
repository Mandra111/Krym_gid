from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

from extensions import db
from models import User

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("catalog.index"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not username or not email or not password:
            flash("Пожалуйста, заполните все обязательные поля.", "danger")
            return render_template("register.html")

        if len(password) < 6:
            flash("Пароль должен содержать не менее 6 символов.", "warning")
            return render_template("register.html")

        if password != confirm_password:
            flash("Введённые пароли не совпадают.", "danger")
            return render_template("register.html")

        existing_user = User.query.filter(
            (User.username == username) | (User.email == email)
        ).first()
        if existing_user:
            flash("Пользователь с таким логином или почтой уже существует.", "danger")
            return render_template("register.html")

        new_user = User(username=username, email=email)
        new_user.set_password(password)

        db.session.add(new_user)
        db.session.commit()

        login_user(new_user)
        flash(f"Добро пожаловать в «Крым Гид», {new_user.username}!", "success")
        return redirect(url_for("catalog.index"))

    return render_template("register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("catalog.index"))

    if request.method == "POST":
        login_input = request.form.get("login_input", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter(
            (User.username == login_input) | (User.email == login_input.lower())
        ).first()

        if user and user.check_password(password):
            login_user(user)
            flash(f"Рады снова видеть вас, {user.username}!", "success")
            next_page = request.args.get("next")
            return redirect(next_page or url_for("catalog.index"))

        flash("Неверный логин (email) или пароль.", "danger")

    return render_template("login.html")


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    flash("Вы вышли из аккаунта.", "info")
    return redirect(url_for("catalog.index"))