"""Canonical upload names; weights affect printed labels only."""

ACTIVE_BRANDS = ("Clean Eats", "Made Active")

SUMMARY_MEAL_ORDER = ['Spaghetti Bolognese', 'Beef Chow Mein', "Shepherd's Pie", 'Beef Burrito Bowl', 'Beef Meatballs', 'Lebanese Beef Stew', 'Mongolian Beef', 'Chicken with Sweet Potato and Beans', 'Chicken Parma', 'Chicken Pesto Pasta', 'Chicken and Broccoli Pasta', 'Butter Chicken', 'Thai Green Chicken Curry', 'Moroccan Chicken', 'Steak with Mushroom Sauce', 'Creamy Chicken & Mushroom Gnocchi', 'Roasted Lemon Chicken & Potatoes', 'Beef Lasagna', 'Lamb Souvlaki', 'Baked Family Lasagna', 'Sunday Roast Lamb', 'Smashed Burger', 'Creamy Fettuccine']

# Finished-meal net weights from GS1_Products, 13 August 2026 barcode master.
# Exact workbook rows and name mappings are documented in WEIGHT_SOURCES.md.
MEAL_WEIGHTS_G = {'Spaghetti Bolognese': 380, 'Beef Chow Mein': 360, "Shepherd's Pie": 360, 'Beef Burrito Bowl': 400, 'Beef Meatballs': 370, 'Lebanese Beef Stew': 350, 'Mongolian Beef': 360, 'Chicken with Sweet Potato and Beans': 320, 'Chicken Parma': 350, 'Chicken Pesto Pasta': 330, 'Chicken and Broccoli Pasta': 350, 'Butter Chicken': 380, 'Thai Green Chicken Curry': 370, 'Moroccan Chicken': 320, 'Steak with Mushroom Sauce': 380, 'Creamy Chicken & Mushroom Gnocchi': 450, 'Roasted Lemon Chicken & Potatoes': 340, 'Beef Lasagna': 350, 'Lamb Souvlaki': 300, 'Baked Family Lasagna': 1500, 'Sunday Roast Lamb': 380, 'Smashed Burger': 380, 'Creamy Fettuccine': 400}

# All current meals have their supplied production components mapped.
PENDING_RECIPE_MEALS = ()

def meal_label(name):
    weight = MEAL_WEIGHTS_G.get(name)
    return f"{name} - {weight:g}g" if weight is not None else name

def check_recipe_readiness(meal_totals):
    pending = [name for name in PENDING_RECIPE_MEALS if meal_totals.get(name.upper(), 0) > 0]
    if pending:
        raise ValueError("Production instructions are still needed for: " + ", ".join(pending))


# Compatibility for old cleaned uploads, saved runs and section inputs.
# Printed names and newly saved data always use the current meal name.
def canonical_meal_name(name):
    value = str(name).strip()
    if value.casefold() in ('naked chicken parma', 'chicken parma', 'chicken parma with seasoned potato'):
        return 'Chicken Parma'
    # Made Active sells the same recipe under a different storefront title.
    # Resolve only this meal's known spellings; keep unrelated names unchanged.
    chicken_name = ' '.join(value.casefold().replace('&', ' and ').split())
    if chicken_name in (
        'chicken with green beans and sweet potato',
        'chicken with sweet potato and beans',
    ):
        return 'Chicken with Sweet Potato and Beans'
    return value
