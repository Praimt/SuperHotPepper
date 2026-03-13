from datetime import date, datetime

from . import db


disease_variety_link = db.Table(
    "disease_variety_link",
    db.Column("disease_id", db.Integer, db.ForeignKey("diseases.id"), primary_key=True),
    db.Column("variety_id", db.Integer, db.ForeignKey("varieties.id"), primary_key=True),
)


class Variety(db.Model):
    __tablename__ = "varieties"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)
    shu_min = db.Column(db.Integer, nullable=False)
    shu_max = db.Column(db.Integer, nullable=False)
    category = db.Column(db.String(80), nullable=False)
    color_cycle = db.Column(db.String(80), nullable=False)
    maturity_days = db.Column(db.String(40), nullable=False)
    fruit_size = db.Column(db.String(40), nullable=False)
    optimal_temperature = db.Column(db.String(40), nullable=False)
    description = db.Column(db.Text, nullable=False)


class Plant(db.Model):
    __tablename__ = "plants"
    id = db.Column(db.Integer, primary_key=True)
    variety_id = db.Column(db.Integer, db.ForeignKey("varieties.id"), nullable=False)
    nickname = db.Column(db.String(120), nullable=False)
    planted_at = db.Column(db.Date, nullable=False, default=date.today)
    method = db.Column(db.String(30), nullable=False)
    pot_size = db.Column(db.String(30), nullable=False)
    location = db.Column(db.String(60), nullable=False)
    status = db.Column(db.String(40), nullable=False, default="Рассада")

    variety = db.relationship("Variety", backref="plants")


class DiaryEntry(db.Model):
    __tablename__ = "diary_entries"
    id = db.Column(db.Integer, primary_key=True)
    plant_id = db.Column(db.Integer, db.ForeignKey("plants.id"), nullable=False)
    entry_date = db.Column(db.Date, nullable=False, default=date.today)
    entry_type = db.Column(db.String(40), nullable=False)
    text = db.Column(db.Text, nullable=False)
    tags = db.Column(db.String(255), default="")


class Event(db.Model):
    __tablename__ = "events"
    id = db.Column(db.Integer, primary_key=True)
    plant_id = db.Column(db.Integer, db.ForeignKey("plants.id"), nullable=False)
    title = db.Column(db.String(140), nullable=False)
    event_type = db.Column(db.String(40), nullable=False)
    starts_at = db.Column(db.DateTime, nullable=False)
    recurrence = db.Column(db.String(40), default="none")


class FertilizerRecipe(db.Model):
    __tablename__ = "fertilizer_recipes"
    id = db.Column(db.Integer, primary_key=True)
    stage = db.Column(db.String(50), nullable=False)
    npk_ratio = db.Column(db.String(20), nullable=False)
    dosage_per_liter = db.Column(db.Float, nullable=False)


class FertilizerLog(db.Model):
    __tablename__ = "fertilizer_logs"
    id = db.Column(db.Integer, primary_key=True)
    plant_id = db.Column(db.Integer, db.ForeignKey("plants.id"), nullable=False)
    recipe_id = db.Column(db.Integer, db.ForeignKey("fertilizer_recipes.id"), nullable=False)
    liters = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)


class Disease(db.Model):
    __tablename__ = "diseases"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False, unique=True)
    description = db.Column(db.Text, nullable=False)
    diagnosis = db.Column(db.Text, nullable=False)
    treatment = db.Column(db.Text, nullable=False)
    prevention = db.Column(db.Text, nullable=False)
    varieties = db.relationship("Variety", secondary=disease_variety_link, backref="diseases")


class CookingRecipe(db.Model):
    __tablename__ = "cooking_recipes"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(120), nullable=False)
    heat_level = db.Column(db.String(30), nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    ingredients = db.Column(db.Text, nullable=False)
    instructions = db.Column(db.Text, nullable=False)


class HarvestLog(db.Model):
    __tablename__ = "harvest_logs"
    id = db.Column(db.Integer, primary_key=True)
    plant_id = db.Column(db.Integer, db.ForeignKey("plants.id"), nullable=False)
    harvested_at = db.Column(db.Date, nullable=False, default=date.today)
    grams = db.Column(db.Float, nullable=False)


class Photo(db.Model):
    __tablename__ = "photos"
    id = db.Column(db.Integer, primary_key=True)
    target_type = db.Column(db.String(40), nullable=False)
    target_id = db.Column(db.Integer, nullable=False)
    path = db.Column(db.String(255), nullable=False)


class Setting(db.Model):
    __tablename__ = "settings"
    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(120), nullable=False, unique=True)
    value = db.Column(db.Text, nullable=False)
