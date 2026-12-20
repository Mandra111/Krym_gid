from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from extensions import db
from models import Attraction, Favorite

profile_bp = Blueprint("profile", __name__, url_prefix="/profile")


@profile_bp.route("/")
@login_required
def dashboard():
    user_favorites = (
        Favorite.query.filter_by(user_id=current_user.id)
        .order_by(Favorite.created_at.desc())
        .all()
    )
    return render_template("profile.html", favorites=user_favorites)


@profile_bp.route("/favorite/<int:attraction_id>", methods=["POST"])
@login_required
def toggle_favorite(attraction_id: int):
    attraction = db.get_or_404(Attraction, attraction_id)

    existing = Favorite.query.filter_by(
        user_id=current_user.id, attraction_id=attraction.id
    ).first()

    if existing:
        db.session.delete(existing)
        db.session.commit()
        flash(f"«{attraction.name}» удалено из Избранного.", "info")
    else:
        new_fav = Favorite(user_id=current_user.id, attraction_id=attraction.id)
        db.session.add(new_fav)
        db.session.commit()
        flash(f"«{attraction.name}» сохранено в Избранное!", "success")

    return redirect(request.referrer or url_for("catalog.detail", attraction_id=attraction.id))