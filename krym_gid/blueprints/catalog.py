from flask import Blueprint, render_template, request
from flask_login import current_user
from sqlalchemy import or_

from extensions import db
from models import Attraction, Category, Favorite, PageView
from services.external_api import fetch_current_weather, fetch_wiki_info

catalog_bp = Blueprint("catalog", __name__)


@catalog_bp.route("/")
def index():
    categories = Category.query.order_by(Category.id).all()
    featured_attractions = Attraction.query.limit(6).all()
    total_count = Attraction.query.count()

    return render_template(
        "index.html",
        categories=categories,
        featured_attractions=featured_attractions,
        total_count=total_count,
    )


@catalog_bp.route("/catalog")
@catalog_bp.route("/catalog/<string:category_slug>")
def list_attractions(category_slug: str | None = None):
    categories = Category.query.order_by(Category.id).all()
    search_query = request.args.get("q", "").strip()
    access_filter = request.args.get("access", "").strip()

    query = Attraction.query
    active_category = None

    if category_slug:
        active_category = Category.query.filter_by(slug=category_slug).first_or_404()
        query = query.filter_by(category_id=active_category.id)

    if access_filter in ("Платный", "Бесплатный"):
        query = query.filter_by(access_type=access_filter)

    if search_query:
        pattern = f"%{search_query}%"
        query = query.filter(
            or_(
                Attraction.name.ilike(pattern),
                Attraction.keywords.ilike(pattern),
                Attraction.region.ilike(pattern),
                Attraction.short_description.ilike(pattern),
            )
        )

    attractions = query.order_by(Attraction.name).all()

    favorite_ids = set()
    if current_user.is_authenticated:
        favs = Favorite.query.filter_by(user_id=current_user.id).all()
        favorite_ids = {fav.attraction_id for fav in favs}

    return render_template(
        "catalog.html",
        attractions=attractions,
        categories=categories,
        active_category=active_category,
        search_query=search_query,
        access_filter=access_filter,
        favorite_ids=favorite_ids,
    )


@catalog_bp.route("/attraction/<int:attraction_id>")
def detail(attraction_id: int):
    attraction = db.get_or_404(Attraction, attraction_id)

    view_record = PageView(
        attraction_id=attraction.id,
        user_id=current_user.id if current_user.is_authenticated else None,
    )
    db.session.add(view_record)
    db.session.commit()

    wiki_data = fetch_wiki_info(attraction.wiki_title)
    weather_data = fetch_current_weather(attraction.latitude, attraction.longitude)

    is_favorite = False
    if current_user.is_authenticated:
        is_favorite = (
            Favorite.query.filter_by(
                user_id=current_user.id, attraction_id=attraction.id
            ).first()
            is not None
        )

    views_count = PageView.query.filter_by(attraction_id=attraction.id).count()

    return render_template(
        "detail.html",
        attraction=attraction,
        wiki_data=wiki_data,
        weather_data=weather_data,
        is_favorite=is_favorite,
        views_count=views_count,
    )