from flask import Blueprint, render_template
from sqlalchemy import desc, func

from extensions import db
from models import Attraction, Category, Favorite, PageView, User

analytics_bp = Blueprint("analytics", __name__, url_prefix="/analytics")


@analytics_bp.route("/")
def stats():
    total_attractions = Attraction.query.count()
    total_views = PageView.query.count()
    total_favorites = Favorite.query.count()
    total_users = User.query.count()

    top_viewed_rows = (
        db.session.query(
            Attraction,
            func.count(PageView.id).label("views_count"),
        )
        .outerjoin(PageView, PageView.attraction_id == Attraction.id)
        .group_by(Attraction.id)
        .order_by(desc("views_count"), Attraction.name)
        .limit(10)
        .all()
    )

    max_views = top_viewed_rows[0][1] if top_viewed_rows and top_viewed_rows[0][1] > 0 else 1
    top_attractions = [
        {
            "attraction": attr,
            "views": count,
            "percent": round((count / max_views) * 100) if total_views > 0 else 0,
        }
        for attr, count in top_viewed_rows
    ]

    category_rows = (
        db.session.query(
            Category.name,
            Category.slug,
            func.count(func.distinct(Attraction.id)).label("objects_count"),
            func.count(PageView.id).label("views_count"),
        )
        .outerjoin(Attraction, Attraction.category_id == Category.id)
        .outerjoin(PageView, PageView.attraction_id == Attraction.id)
        .group_by(Category.id)
        .order_by(desc("objects_count"))
        .all()
    )

    category_distribution = [
        {
            "name": name,
            "slug": slug,
            "objects_count": obj_count,
            "views_count": v_count,
            "share_percent": round((obj_count / total_attractions) * 100, 1)
            if total_attractions
            else 0,
        }
        for name, slug, obj_count, v_count in category_rows
    ]

    access_rows = (
        db.session.query(
            Attraction.access_type,
            func.count(Attraction.id),
        )
        .group_by(Attraction.access_type)
        .all()
    )

    access_distribution = [
        {
            "access_type": acc_type,
            "count": cnt,
            "percent": round((cnt / total_attractions) * 100, 1)
            if total_attractions
            else 0,
        }
        for acc_type, cnt in access_rows
    ]

    return render_template(
        "analytics.html",
        total_attractions=total_attractions,
        total_views=total_views,
        total_favorites=total_favorites,
        total_users=total_users,
        top_attractions=top_attractions,
        category_distribution=category_distribution,
        access_distribution=access_distribution,
    )