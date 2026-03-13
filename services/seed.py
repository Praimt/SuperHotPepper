from datetime import date, datetime, timedelta

from models import db
from models.entities import (
    CookingRecipe,
    Disease,
    Event,
    FertilizerRecipe,
    HarvestLog,
    Plant,
    Variety,
)


def seed_if_empty():
    if Variety.query.count() > 0:
        return

    varieties = [
        Variety(name="Халапеньо", shu_min=2500, shu_max=8000, category="Мягко-острый", color_cycle="Зелёный → Красный", maturity_days="70–80", fruit_size="5–9 см", optimal_temperature="21–32°C", description="Неприхотливый сорт для балкона и подоконника."),
        Variety(name="Хабанеро", shu_min=100000, shu_max=350000, category="Очень острый", color_cycle="Зелёный → Оранжевый/Красный", maturity_days="90–120", fruit_size="2–6 см", optimal_temperature="24–35°C", description="Любит тепло и свет, чувствителен к переливу."),
        Variety(name="Призрак", shu_min=855000, shu_max=1041427, category="Экстремально острый", color_cycle="Зелёный → Красный", maturity_days="120–150", fruit_size="6–8 см", optimal_temperature="24–33°C", description="Требует стабильного микроклимата и длинный сезон."),
        Variety(name="Каролина Рипер", shu_min=1400000, shu_max=2200000, category="Рекордная острота", color_cycle="Зелёный → Красный", maturity_days="120–150", fruit_size="3–7 см", optimal_temperature="24–35°C", description="Самый требовательный сорт с длинным периодом роста."),
    ]
    db.session.add_all(varieties)

    recipes = [
        FertilizerRecipe(stage="Рассада", npk_ratio="1:1:1", dosage_per_liter=0.8),
        FertilizerRecipe(stage="Вегетация", npk_ratio="3:1:2", dosage_per_liter=1.8),
        FertilizerRecipe(stage="Цветение", npk_ratio="1:3:2", dosage_per_liter=1.6),
        FertilizerRecipe(stage="Плодоношение", npk_ratio="1:1:3", dosage_per_liter=1.7),
    ]
    db.session.add_all(recipes)
    db.session.flush()

    plant = Plant(variety=varieties[1], nickname="Haba-01", planted_at=date.today() - timedelta(days=32), method="семена", pot_size="7 л", location="балкон", status="Цветение")
    db.session.add(plant)
    db.session.flush()

    db.session.add_all([
        Event(plant_id=plant.id, title="Полив", event_type="полив", starts_at=datetime.utcnow() + timedelta(days=1), recurrence="3d"),
        Event(plant_id=plant.id, title="Подкормка", event_type="подкормка", starts_at=datetime.utcnow() + timedelta(days=3), recurrence="14d"),
    ])
    db.session.add(HarvestLog(plant_id=plant.id, grams=180))

    disease_names = ["Фитофтороз", "Вершинная гниль", "Мучнистая роса", "Чёрная ножка", "Фузариоз", "Бактериальная пятнистость", "Паутинный клещ", "Тля", "Белокрылка", "Трипсы"]
    for name in disease_names:
        db.session.add(
            Disease(
                name=name,
                description="Типичные симптомы и условия появления.",
                diagnosis="Проверьте листья, стебли и влажность субстрата.",
                treatment="Изолируйте растение, удалите поражённые части, обработайте препаратом.",
                prevention="Стабильная вентиляция, санитария и контроль полива.",
            )
        )

    cooking = [
        "Соус Хабанеро", "Sriracha", "Carolina Fire", "Сушёный Призрак", "Аджика", "Маринованный Халапеньо", "Острое масло", "Чили-паста"
    ]
    for title in cooking:
        db.session.add(CookingRecipe(title=title, heat_level="Высокий", duration_minutes=30, ingredients="Перец, чеснок, соль, уксус", instructions="Смешайте, уварите, разлейте по банкам."))

    db.session.commit()
