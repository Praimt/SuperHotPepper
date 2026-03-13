from datetime import date

from flask import Blueprint, jsonify, render_template, request

from models import db
from models.entities import CookingRecipe, Disease, Event, HarvestLog, Plant, Variety

bp = Blueprint("main", __name__)


@bp.get("/")
def dashboard():
    plants = Plant.query.all()
    varieties = Variety.query.order_by(Variety.shu_max).all()
    events = Event.query.order_by(Event.starts_at).limit(5).all()
    harvest = HarvestLog.query.all()
    return render_template("index.html", plants=plants, varieties=varieties, events=events, harvest=harvest, today=date.today())


@bp.get("/catalog")
def catalog():
    return render_template("catalog.html", varieties=Variety.query.order_by(Variety.shu_max).all())


@bp.post("/catalog/add")
def add_variety():
    data = request.get_json(force=True)
    variety = Variety(
        name=data["name"],
        shu_min=int(data["shu_min"]),
        shu_max=int(data["shu_max"]),
        category=data["category"],
        color_cycle=data.get("color_cycle", "Зелёный → Красный"),
        maturity_days=data.get("maturity_days", "90-120"),
        fruit_size=data.get("fruit_size", "5 см"),
        optimal_temperature=data.get("optimal_temperature", "24-30°C"),
        description=data.get("description", "Пользовательский сорт"),
    )
    db.session.add(variety)
    db.session.commit()
    return jsonify({"ok": True, "id": variety.id})


@bp.get("/api/stats")
def stats_api():
    harvest = HarvestLog.query.all()
    total = sum(item.grams for item in harvest)
    return jsonify(
        {
            "total_harvest_grams": total,
            "plants": Plant.query.count(),
            "varieties": Variety.query.count(),
            "diseases": Disease.query.count(),
            "recipes": CookingRecipe.query.count(),
            "today": date.today().isoformat(),
        }
    )
