from ingredient_labels import ingredient_cell
from quantities import normalize_meal_totals
import math
from utils import fmt_int_up, fmt_weight

def draw_fridge_section(pdf, meal_totals, xpos, col_w, ch, pad, bottom, start_y=None):
    meal_totals = normalize_meal_totals(meal_totals)
    left_x = xpos[0]
    right_x = xpos[1]
    y = start_y or pdf.get_y()
    pdf.set_y(y)
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "To Pack In Fridge", ln=1, align='C')
    pdf.ln(2)

    # Table 1: Sauces to Prepare (left col)
    left_y = pdf.get_y()
    pdf.set_xy(left_x, left_y)
    pdf.set_font("Arial", "B", 11)
    pdf.set_fill_color(230, 230, 230)
    pdf.cell(col_w, ch, "Sauces to Prepare", ln=1, fill=True)

    pdf.set_x(left_x)
    pdf.set_font("Arial", "B", 8)
    for h, w in [("Sauce", 0.4), ("Qty", 0.2), ("Amt", 0.2), ("Total", 0.2)]:
        pdf.cell(col_w * w, ch, h, 1)
    pdf.ln(ch)

    pdf.set_font("Arial", "", 8)
    sauces = [
        ("MONGOLIAN", 70, "MONGOLIAN BEEF"),
        ("MEATBALLS", 120, "BEEF MEATBALLS"),
        ("LEMON", 50, "ROASTED LEMON CHICKEN & POTATOES"),
        ("MUSHROOM", 100, "STEAK WITH MUSHROOM SAUCE"),
        ("BURRITO SAUCE", 43, "BEEF BURRITO BOWL"),
    ]
    for sauce, qty, meal_key in sauces:
        amt = meal_totals.get(meal_key.upper(), 0)
        total = qty * amt
        pdf.set_x(left_x)
        ingredient_cell(pdf, col_w * 0.4, ch, "fridge_section", "Sauces to Prepare", sauce)
        pdf.cell(col_w * 0.2, ch, fmt_int_up(qty), 1)
        pdf.cell(col_w * 0.2, ch, str(int(amt)), 1)
        pdf.cell(col_w * 0.2, ch, fmt_int_up(total), 1)
        pdf.ln(ch)
    left_end_y = pdf.get_y()

    # Table 2: Beef Burrito Mix (right col, with Batches)
    pdf.set_xy(right_x, left_y)
    pdf.set_font("Arial", "B", 11)
    pdf.set_fill_color(230, 230, 230)
    pdf.cell(col_w, ch, "Beef Burrito Mix", ln=1, fill=True)

    pdf.set_x(right_x)
    pdf.set_font("Arial", "B", 8)
    for h, w in [("Ingredient", 0.4), ("Qty", 0.16), ("Amt", 0.13), ("Total", 0.17), ("Batches", 0.14)]:
        pdf.cell(col_w * w, ch, h, 1)
    pdf.ln(ch)

    pdf.set_font("Arial", "", 8)
    amt = meal_totals.get("BEEF BURRITO BOWL", 0)
    batches = math.ceil(amt / 60) if amt else 1

    for ing, qty in [("Salsa", 43), ("Black Beans", 50), ("Corn", 50), ("Rice", 130)]:
        total = qty * amt
        total_per_batch = math.ceil(total / batches) if batches else total
        pdf.set_x(right_x)
        ingredient_cell(pdf, col_w * 0.4, ch, "fridge_section", "Beef Burrito Mix", ing)
        pdf.cell(col_w * 0.16, ch, fmt_int_up(qty), 1)
        pdf.cell(col_w * 0.13, ch, str(int(amt)), 1)
        pdf.cell(col_w * 0.17, ch, fmt_int_up(total_per_batch), 1)
        pdf.cell(col_w * 0.14, ch, str(batches), 1)
        pdf.ln(ch)
    right_end_y = pdf.get_y()

    # Table 3: Parma Mix (below both)
    parma_start_y = max(left_end_y, right_end_y) + pad
    pdf.set_xy(left_x, parma_start_y)
    pdf.set_font("Arial", "B", 11)
    pdf.set_fill_color(230, 230, 230)
    pdf.cell(col_w, ch, "Parma Mix", ln=1, fill=True)

    pdf.set_x(left_x)
    pdf.set_font("Arial", "B", 8)
    for h, w in [("Ingredient", 0.4), ("Qty", 0.2), ("Amt", 0.2), ("Total", 0.2)]:
        pdf.cell(col_w * w, ch, h, 1)
    pdf.ln(ch)

    pdf.set_font("Arial", "", 8)
    parma_amt = meal_totals.get("CHICKEN PARMA", 0)

    for ing, qty in [("Napoli Sauce", 50), ("Mozzarella Cheese", 40)]:
        total = qty * parma_amt
        pdf.set_x(left_x)
        ingredient_cell(pdf, col_w * 0.4, ch, "fridge_section", "Parma Mix", ing)
        pdf.cell(col_w * 0.2, ch, fmt_int_up(qty), 1)
        pdf.cell(col_w * 0.2, ch, str(int(parma_amt)), 1)
        pdf.cell(col_w * 0.2, ch, fmt_int_up(total), 1)
        pdf.ln(ch)

    parma_end_y = pdf.get_y()

    # Table 4: Chicken Pesto Sundried (below Parma Mix)
    sundried_start_y = parma_end_y + pad
    pdf.set_xy(left_x, sundried_start_y)
    pdf.set_font("Arial", "B", 11)
    pdf.set_fill_color(230, 230, 230)
    pdf.cell(col_w, ch, "Chicken Pesto Sundried", ln=1, fill=True)

    pdf.set_x(left_x)
    pdf.set_font("Arial", "B", 8)
    for h, w in [("Ingredient", 0.4), ("Qty", 0.2), ("Meals", 0.2), ("Total", 0.2)]:
        pdf.cell(col_w * w, ch, h, 1)
    pdf.ln(ch)

    pdf.set_font("Arial", "", 8)
    pesto_meals = meal_totals.get("CHICKEN PESTO PASTA", 0)
    sundried_qty = 24
    sundried_total = sundried_qty * pesto_meals

    pdf.set_x(left_x)
    ingredient_cell(pdf, col_w * 0.4, ch, "fridge_section", "Chicken Pesto Sundried", "Sundried Tomatos")
    pdf.cell(col_w * 0.2, ch, fmt_int_up(sundried_qty), 1)
    pdf.cell(col_w * 0.2, ch, str(int(pesto_meals)), 1)
    pdf.cell(col_w * 0.2, ch, fmt_int_up(sundried_total), 1)

    return pdf.get_y() + pad
