from ingredient_labels import ingredient_cell
from quantities import normalize_meal_totals
from bulk_section import bulk_sections
import math
from utils import fmt_int_up, fmt_qty


def draw_prepack_room_section(pdf, meal_totals, xpos, col_w, ch, pad, bottom, start_y=None):
    """
    Pre-Pack Room (combined section)

    Structure:
    - Sauces/Mixes to Prepare
    - Sauces/Mixes to Get Ready
    - Ingredients to Get Ready
    - Chicken to Mix
    - Rice to Mix
    - Prepack Cooked Ingredient Checks (placeholder for now)
    """
    meal_totals = normalize_meal_totals(meal_totals)

    # Start on a new page for cleanliness
    pdf.add_page()

    # Main title
    pdf.set_font("Arial", "B", 14)
    pdf.cell(0, 10, "Pre-Pack Room", ln=1, align="C")
    pdf.ln(2)

    def ensure_page_space(block_h: float):
        if pdf.get_y() + block_h > bottom:
            pdf.add_page()
            pdf.set_font("Arial", "B", 14)
            pdf.cell(0, 10, "Pre-Pack Room (cont.)", ln=1, align="C")
            pdf.ln(2)

    def draw_group_heading(title: str, first_table_rows=0):
        # Centered, slightly smaller than main title
        # Keep the heading with its first table when added components change
        # page boundaries.
        ensure_page_space(10 + first_table_rows * ch + pad)
        pdf.set_font("Arial", "B", 12)
        pdf.cell(0, 8, title, ln=1, align="C")
        pdf.ln(1)

    def table_title(x, title):
        pdf.set_xy(x, pdf.get_y())
        pdf.set_font("Arial", "B", 11)
        pdf.set_fill_color(230, 230, 230)
        pdf.cell(col_w, ch, title, ln=1, fill=True)

    def table_headers(x, cols):
        pdf.set_x(x)
        pdf.set_font("Arial", "B", 8)
        for label, frac in cols:
            pdf.cell(col_w * frac, ch, label, 1)
        pdf.ln(ch)
        pdf.set_font("Arial", "", 8)

    # -------------------
    # Column helpers (within a group)
    # -------------------
    def group_init_heights():
        y0 = pdf.get_y()
        return [y0, y0]

    def choose_col(heights):
        return 0 if heights[0] <= heights[1] else 1

    def ensure_space_in_group(heights, block_h, group_heading=None):
        col = choose_col(heights)
        if heights[col] + block_h > bottom:
            col2 = 1 - col
            if heights[col2] + block_h <= bottom:
                col = col2
            else:
                pdf.add_page()
                pdf.set_font("Arial", "B", 14)
                pdf.cell(0, 10, "Pre-Pack Room (cont.)", ln=1, align="C")
                pdf.ln(2)
                if group_heading:
                    pdf.set_font("Arial", "B", 12)
                    pdf.cell(0, 8, group_heading, ln=1, align="C")
                    pdf.ln(1)
                heights = group_init_heights()
                col = 0
        return heights, col

    def end_group(heights):
        pdf.set_y(max(heights) + pad)

    def component_table(heights, group, title, ingredient, qty, meal):
        heights, col = ensure_space_in_group(heights, 3 * ch + pad, group)
        x = xpos[col]
        pdf.set_xy(x, heights[col])
        table_title(x, title)
        table_headers(x, [("Ingredient", 0.4), ("Qty", 0.2), ("Amt", 0.2), ("Total", 0.2)])
        amt = meal_totals.get(meal.upper(), 0)
        pdf.set_x(x)
        ingredient_cell(pdf, col_w * .4, ch, "prepack_room_section", title, ingredient)
        for value, width in [(fmt_qty(qty), .2),
                             (str(amt), .2), (fmt_int_up(qty * amt), .2)]:
            pdf.cell(col_w * width, ch, value, 1)
        pdf.ln(ch)
        heights[col] = pdf.get_y() + pad
        return heights

    # -------------------
    # Sauces/Mixes to Prepare
    # -------------------
    draw_group_heading("Sauces/Mixes to Prepare", 5)
    heights = group_init_heights()

    # Lamb Sauce
    lamb = {
        "title": "Lamb Sauce",
        "meal_key": "Lamb Souvlaki",
        "ingredients": [("Greek Yogurt", 20), ("Garlic", 1), ("Salt", 0.2)],
    }

    block_h = (2 + len(lamb["ingredients"])) * ch + pad
    heights, col = ensure_space_in_group(heights, block_h, "Sauces/Mixes to Prepare")
    x = xpos[col]
    y = heights[col]
    pdf.set_xy(x, y)
    table_title(x, lamb["title"])
    table_headers(x, [("Ingredient", 0.3), ("Meal Amount", 0.2), ("Total Meals", 0.2), ("Required", 0.3)])

    tm = meal_totals.get(lamb["meal_key"].upper(), 0) or 0
    for ing, am in lamb["ingredients"]:
        req = (am * tm)
        pdf.set_x(x)
        ingredient_cell(pdf, col_w * 0.3, ch, "prepack_room_section", lamb["title"], ing, 20)
        pdf.cell(col_w * 0.2, ch, fmt_qty(am), 1)          # exact
        pdf.cell(col_w * 0.2, ch, str(int(tm)), 1)
        pdf.cell(col_w * 0.3, ch, fmt_int_up(req), 1)       # totals rounded up
        pdf.ln(ch)

    heights[col] = pdf.get_y() + pad
    heights = component_table(heights, "Sauces/Mixes to Prepare", "Burger Sauce",
                              "Burger Sauce Container", 1, "Smashed Burger")
    end_group(heights)

    # -------------------
    # Sauces/Mixes to Get Ready
    # -------------------
    draw_group_heading("Sauces/Mixes to Get Ready", 10)
    heights = group_init_heights()

    # Chunky Salsa now serves Beef Burrito Bowl only.
    burrito_meals = meal_totals.get("BEEF BURRITO BOWL", 0) or 0
    chunky_salsa_amt = int(burrito_meals)
    chunky_salsa_total = 45 * burrito_meals

    sauces_to_get_ready = [
        ("Mongolian", 70, "MONGOLIAN BEEF"),
        ("Meatballs", 100, "BEEF MEATBALLS"),
        ("Lemon", 50, "ROASTED LEMON CHICKEN & POTATOES"),
        ("Mushroom", None, None),
        ("Napoli Sauce", 40, "CHICKEN PARMA"),
        # removed from print: ("Burrito Sauce", 43, "BEEF BURRITO BOWL"),
        # printed combined row:
        ("Chunky Salsa", None, None),
        ("Gravy Sauce", 63, "SUNDAY ROAST LAMB"),
        ("Moroccan Chickpeas", 180, "MOROCCAN CHICKEN"),
    ]

    block_h = (2 + len(sauces_to_get_ready)) * ch + pad
    heights, col = ensure_space_in_group(heights, block_h, "Sauces/Mixes to Get Ready")
    x = xpos[col]
    y = heights[col]
    pdf.set_xy(x, y)
    table_title(x, "Sauces to Get Ready")
    table_headers(x, [("Sauce", 0.4), ("Qty", 0.2), ("Amt", 0.2), ("Total", 0.2)])

    for sauce, qty, meal_key in sauces_to_get_ready:
        if sauce == "Mushroom":
            steak_meals = meal_totals.get("STEAK WITH MUSHROOM SAUCE", 0)
            fettuccine_meals = meal_totals.get("CREAMY FETTUCCINE", 0)
            pdf.set_x(x)
            ingredient_cell(pdf, col_w * .4, ch, "prepack_room_section", "Sauces to Get Ready", "Mushroom")
            for value, width in [("", .2),
                                 (str(steak_meals + fettuccine_meals), .2),
                                 (fmt_int_up(100 * steak_meals + 170 * fettuccine_meals), .2)]:
                pdf.cell(col_w * width, ch, value, 1)
            pdf.ln(ch)
            continue
        if sauce == "Chunky Salsa":
            # Qty blank; total is 45g per burrito meal.
            pdf.set_x(x)
            ingredient_cell(pdf, col_w * 0.4, ch, "prepack_room_section", "Sauces to Get Ready", "Chunky Salsa")
            pdf.cell(col_w * 0.2, ch, "", 1)  # qty blank
            pdf.cell(col_w * 0.2, ch, str(int(chunky_salsa_amt)), 1)
            pdf.cell(col_w * 0.2, ch, fmt_int_up(chunky_salsa_total), 1)
            pdf.ln(ch)
            continue

        if sauce == "Moroccan Chickpeas":
            # Preserve the meal-name fallbacks used by the former cooked-check row.
            amt = next((meal_totals[key] or 0 for key in
                        ("MOROCCAN CHICKEN", "MORROCAN CHICKEN", "MOROCCAN", "MORROCAN")
                        if key in meal_totals), 0)
        else:
            amt = meal_totals.get(meal_key.upper(), 0) or 0
        total = qty * amt
        pdf.set_x(x)
        ingredient_cell(pdf, col_w * 0.4, ch, "prepack_room_section", "Sauces to Get Ready", sauce)
        pdf.cell(col_w * 0.2, ch, fmt_qty(qty), 1)          # exact
        pdf.cell(col_w * 0.2, ch, str(int(amt)), 1)
        pdf.cell(col_w * 0.2, ch, fmt_int_up(total), 1)     # totals rounded up
        pdf.ln(ch)

    heights[col] = pdf.get_y() + pad

    # NEW: Meat to Get Ready table
    meat_to_get_ready = [
        ("Spaghetti Bolognese", 230, "SPAGHETTI BOLOGNESE"),
        ("Chow Mein", 230, "BEEF CHOW MEIN"),
        ("Shepherd's Pie", 210, "SHEPHERD'S PIE"),
        ("Burrito Bowl", 130, "BEEF BURRITO BOWL"),
        ("Meat Burger Sauce", 160, "SMASHED BURGER"),
    ]

    block_h = (2 + len(meat_to_get_ready)) * ch + pad
    heights, col = ensure_space_in_group(heights, block_h, "Sauces/Mixes to Get Ready")
    x = xpos[col]
    y = heights[col]
    pdf.set_xy(x, y)
    table_title(x, "Meat to Get Ready")
    table_headers(x, [("Meat Mix", 0.4), ("Qty", 0.2), ("Amount", 0.2), ("Total", 0.2)])

    for meat_mix, qty, meal_key in meat_to_get_ready:
        amt = meal_totals.get(meal_key.upper(), 0) or 0
        total = qty * amt
        pdf.set_x(x)
        ingredient_cell(pdf, col_w * 0.4, ch, "prepack_room_section", "Meat to Get Ready", meat_mix, 20)
        pdf.cell(col_w * 0.2, ch, fmt_qty(qty), 1)          # exact
        pdf.cell(col_w * 0.2, ch, str(int(amt)), 1)
        pdf.cell(col_w * 0.2, ch, fmt_int_up(total), 1)     # totals rounded up
        pdf.ln(ch)

    heights[col] = pdf.get_y() + pad
    end_group(heights)

    # -------------------
    # Ingredients to Get Ready
    # -------------------
    draw_group_heading("Ingredients to Get Ready", 3)
    heights = group_init_heights()

    # Parma Cheese (cheese only)
    parma_meals = meal_totals.get("CHICKEN PARMA", 0) or 0
    parma_rows = [("Mozzarella Cheese", 40, parma_meals)]

    block_h = (2 + len(parma_rows)) * ch + pad
    heights, col = ensure_space_in_group(heights, block_h, "Ingredients to Get Ready")
    x = xpos[col]
    y = heights[col]
    pdf.set_xy(x, y)
    table_title(x, "Parma Cheese")
    table_headers(x, [("Ingredient", 0.4), ("Qty", 0.2), ("Amt", 0.2), ("Total", 0.2)])

    for ing, qty, amt in parma_rows:
        total = qty * amt
        pdf.set_x(x)
        ingredient_cell(pdf, col_w * 0.4, ch, "prepack_room_section", "Parma Cheese", ing, 20)
        pdf.cell(col_w * 0.2, ch, fmt_qty(qty), 1)
        pdf.cell(col_w * 0.2, ch, str(int(amt)), 1)
        pdf.cell(col_w * 0.2, ch, fmt_int_up(total), 1)
        pdf.ln(ch)

    heights[col] = pdf.get_y() + pad

    heights = component_table(heights, "Ingredients to Get Ready", "Burger Cheese",
                              "High Melt Cheese", 24, "Smashed Burger")

    # White mash is supplied cooked in 6kg bags, replacing the former cooking
    # recipe and raw-potato preparation requirement.
    mash_meals = (meal_totals.get("STEAK WITH MUSHROOM SAUCE", 0)
                  + meal_totals.get("BEEF MEATBALLS", 0))
    mash_required = 152 * mash_meals
    mash_bags = (mash_required + 5999) // 6000
    heights, col = ensure_space_in_group(heights, 3 * ch + pad, "Ingredients to Get Ready")
    x = xpos[col]
    pdf.set_xy(x, heights[col])
    table_title(x, "White Mashed Potato")
    table_headers(x, [("Ingredient", .32), ("Qty (g)", .15), ("Meals", .15),
                      ("Total (g)", .20), ("Bags (6kg)", .18)])
    pdf.set_x(x)
    ingredient_cell(pdf, col_w * .32, ch, "prepack_room_section", "White Mashed Potato", "White Mashed Potato")
    for value, width in [("152", .15),
                         (str(mash_meals), .15), (str(mash_required), .20), (str(mash_bags), .18)]:
        pdf.cell(col_w * width, ch, value, 1)
    pdf.ln(ch)
    heights[col] = pdf.get_y() + pad

    # Prepared on separate bulk-cooking days: only the finished mash is needed here.
    mash_rows = [
        ("Chicken & Sweet Potato", 130, "CHICKEN WITH SWEET POTATO AND BEANS"),
        ("Shepherds Pie", 150, "SHEPHERD'S PIE"),
    ]
    heights, col = ensure_space_in_group(heights, 5 * ch + pad, "Ingredients to Get Ready")
    x = xpos[col]
    pdf.set_xy(x, heights[col])
    table_title(x, "Sweet Potato Mash")
    table_headers(x, [("Meal", .46), ("Qty (g)", .17), ("Meals", .15), ("Total (g)", .22)])
    sweet_mash_total = 0
    for label, qty, meal_key in mash_rows:
        meals = meal_totals.get(meal_key, 0)
        sweet_mash_total += qty * meals
        pdf.set_x(x)
        for value, width in [(label, .46), (str(qty), .17), (str(meals), .15), (str(qty * meals), .22)]:
            pdf.cell(col_w * width, ch, value, 1)
        pdf.ln(ch)
    pdf.set_x(x)
    pdf.set_font("Arial", "B", 8)
    pdf.cell(col_w * .78, ch, "TOTAL", 1)
    pdf.cell(col_w * .22, ch, str(sweet_mash_total), 1)
    pdf.ln(ch)
    pdf.set_font("Arial", "", 8)
    heights[col] = pdf.get_y() + pad

    # Chicken Pesto Sundried
    pesto_meals = meal_totals.get("CHICKEN PESTO PASTA", 0) or 0
    sundried_qty = 20
    sundried_total = sundried_qty * pesto_meals

    block_h = (2 + 1) * ch + pad
    heights, col = ensure_space_in_group(heights, block_h, "Ingredients to Get Ready")
    x = xpos[col]
    y = heights[col]
    pdf.set_xy(x, y)
    table_title(x, "Chicken Pesto Sundried")
    table_headers(x, [("Ingredient", 0.4), ("Qty", 0.2), ("Meals", 0.2), ("Total", 0.2)])

    pdf.set_x(x)
    ingredient_cell(pdf, col_w * 0.4, ch, "prepack_room_section", "Chicken Pesto Sundried", "Sundried Tomatos")
    pdf.cell(col_w * 0.2, ch, fmt_qty(sundried_qty), 1)
    pdf.cell(col_w * 0.2, ch, str(int(pesto_meals)), 1)
    pdf.cell(col_w * 0.2, ch, fmt_int_up(sundried_total), 1)
    pdf.ln(ch)

    heights[col] = pdf.get_y() + pad
    # Green Beans: reuse the bulk definition without printing it in Bulk.
    green_beans = next(sec for sec in bulk_sections if sec["title"] == "Green Beans")
    qty = green_beans["ingredients"]["Green Beans"]
    meals = sum(int(meal_totals.get(meal.upper(), 0) or 0) for meal in green_beans["meals"])
    heights, col = ensure_space_in_group(heights, 3 * ch + pad, "Ingredients to Get Ready")
    x = xpos[col]
    pdf.set_xy(x, heights[col])
    table_title(x, "Green Beans")
    table_headers(x, [("Ingredient", .4), ("Qty", .2), ("Meals", .2), ("Total", .2)])
    pdf.set_x(x)
    ingredient_cell(pdf, col_w * .4, ch, "prepack_room_section", "Green Beans", "Green Beans")
    for value, width in [(fmt_qty(qty), .2),
                         (str(meals), .2), (fmt_int_up(qty * meals), .2)]:
        pdf.cell(col_w * width, ch, value, 1)
    pdf.ln(ch)
    heights[col] = pdf.get_y() + pad
    end_group(heights)

    # -------------------
    # Chicken to Mix
    # -------------------
    draw_group_heading("Chicken to Mix", 4)
    heights = group_init_heights()

    mixes = [
        ("Pesto", [("Chicken", 107), ("Sauce", 80)], "Chicken Pesto Pasta", 50, 1),
        ("Butter Chicken", [("Chicken", 123), ("Sauce", 90)], "Butter Chicken", 50, 2),
        ("Broccoli Pasta", [("Chicken", 102), ("Sauce", 100)], "CHICKEN AND BROCCOLI PASTA", 50, 1),
        ("Thai", [("Chicken", 115.36), ("Sauce", 92.7)], "THAI GREEN CHICKEN CURRY", 50, 1),
        ("Gnocchi", [("Gnocchi", 147), ("Chicken", 80), ("Sauce", 200), ("Spinach", 25)], "CREAMY CHICKEN & MUSHROOM GNOCCHI", 36, 1),
    ]

    for name, ingredients, meal_key, divisor, extra in mixes:
        block_h = (2 + len(ingredients)) * ch + pad
        heights, col = ensure_space_in_group(heights, block_h, "Chicken to Mix")
        x = xpos[col]
        y = heights[col]
        pdf.set_xy(x, y)

        amt = meal_totals.get(meal_key.upper(), 0) or 0
        if name in ("Pesto", "Thai"):
            # Each tub holds at most 20kg of chicken and sauce combined.
            mix_total = sum(qty * amt for _, qty in ingredients)
            batches = math.ceil(mix_total / 20000) if mix_total else 0
            # Printed component weights round up to whole grams; keep their
            # combined displayed weight within the tub limit too.
            while batches and sum(math.ceil(qty * amt / batches)
                                  for _, qty in ingredients) > 20000:
                batches += 1
        else:
            batches = math.ceil((amt + extra) / divisor) if divisor else 1

        table_title(x, name)
        table_headers(x, [("Ingredient", 0.4), ("Qty/Batch", 0.16), ("Amount", 0.13), ("Total", 0.17), ("Batches", 0.14)])

        for ing, qty in ingredients:
            total = qty * amt
            total_per_batch = math.ceil(total / batches) if batches else total

            pdf.set_x(x)
            ingredient_cell(pdf, col_w * 0.4, ch, "prepack_room_section", name, ing, 20)
            pdf.cell(col_w * 0.16, ch, fmt_qty(qty), 1)
            pdf.cell(col_w * 0.13, ch, str(int(amt)), 1)
            pdf.cell(col_w * 0.17, ch, fmt_int_up(total_per_batch), 1)
            pdf.cell(col_w * 0.14, ch, str(int(batches)), 1)
            pdf.ln(ch)

        heights[col] = pdf.get_y() + pad

    end_group(heights)

    # -------------------
    # Rice to Mix
    # -------------------
    draw_group_heading("Rice to Mix", 6)
    heights = group_init_heights()

    amt = meal_totals.get("BEEF BURRITO BOWL", 0) or 0
    batches = math.ceil(amt / 60) if amt else 1
    burrito_ings = [("Salsa", 43), ("Black Beans", 50), ("Corn", 50), ("Rice", 130)]

    block_h = (2 + len(burrito_ings)) * ch + pad
    heights, col = ensure_space_in_group(heights, block_h, "Rice to Mix")
    x = xpos[col]
    y = heights[col]
    pdf.set_xy(x, y)

    table_title(x, "Beef Burrito")
    table_headers(x, [("Ingredient", 0.4), ("Qty", 0.16), ("Amt", 0.13), ("Total", 0.17), ("Batches", 0.14)])

    for ing, qty in burrito_ings:
        total = qty * amt
        total_per_batch = math.ceil(total / batches) if batches else total
        pdf.set_x(x)
        ingredient_cell(pdf, col_w * 0.4, ch, "prepack_room_section", "Beef Burrito", ing, 20)
        pdf.cell(col_w * 0.16, ch, fmt_qty(qty), 1)
        pdf.cell(col_w * 0.13, ch, str(int(amt)), 1)
        pdf.cell(col_w * 0.17, ch, fmt_int_up(total_per_batch), 1)
        pdf.cell(col_w * 0.14, ch, str(int(batches)), 1)
        pdf.ln(ch)

    heights[col] = pdf.get_y() + pad

    bc_meals = meal_totals.get("BUTTER CHICKEN", 0) or 0
    bc_batches = math.ceil(bc_meals / 70) if bc_meals else 1
    bc_ings = [("Peas", 40), ("Rice", 130)]

    block_h = (2 + len(bc_ings)) * ch + pad
    heights, col = ensure_space_in_group(heights, block_h, "Rice to Mix")
    x = xpos[col]
    y = heights[col]
    pdf.set_xy(x, y)

    table_title(x, "Butter Chicken")
    table_headers(x, [("Ingredient", 0.4), ("Qty", 0.16), ("Amt", 0.13), ("Total", 0.17), ("Batches", 0.14)])

    for ing, qty in bc_ings:
        total = qty * bc_meals
        total_per_batch = math.ceil(total / bc_batches) if bc_batches else total
        pdf.set_x(x)
        ingredient_cell(pdf, col_w * 0.4, ch, "prepack_room_section", "Butter Chicken", ing, 20)
        pdf.cell(col_w * 0.16, ch, fmt_qty(qty), 1)
        pdf.cell(col_w * 0.13, ch, str(int(bc_meals)), 1)
        pdf.cell(col_w * 0.17, ch, fmt_int_up(total_per_batch), 1)
        pdf.cell(col_w * 0.14, ch, str(int(bc_batches)), 1)
        pdf.ln(ch)

    heights[col] = pdf.get_y() + pad
    end_group(heights)

    # -------------------
    # Prepack Cooked Ingredient Checks
    # -------------------
    draw_group_heading("Prepack Cooked Ingredient Checks", 8)
    heights = group_init_heights()

    def get_meals(*meal_keys):
        """Return the first matching meal total from the supplied possible meal keys."""
        for meal_key in meal_keys:
            total = meal_totals.get(meal_key.upper(), None)
            if total is not None:
                return total or 0
        return 0

    def draw_cooked_check_table(title, rows, include_total=False):
        block_rows = len(rows) + (1 if include_total else 0)
        block_h = (2 + block_rows) * ch + pad

        nonlocal heights
        heights, col = ensure_space_in_group(heights, block_h, "Prepack Cooked Ingredient Checks")
        x = xpos[col]
        y = heights[col]
        pdf.set_xy(x, y)

        table_title(x, title)
        table_headers(x, [("Description", 0.44), ("Meals", 0.18), ("Qty (g)", 0.18), ("Total (g)", 0.20)])

        table_total = 0
        for row in rows:
            desc, meals, qty = row[:3]
            # Combined components have different per-meal weights, so their
            # Qty cell is blank and the total is supplied explicitly.
            total = row[3] if len(row) == 4 else (meals or 0) * (qty or 0)
            table_total += total

            pdf.set_x(x)
            ingredient_cell(pdf, col_w * 0.44, ch, "prepack_room_section", title, desc, 26)
            pdf.cell(col_w * 0.18, ch, str(int(meals or 0)), 1)
            pdf.cell(col_w * 0.18, ch, "" if qty is None else fmt_qty(qty), 1)
            pdf.cell(col_w * 0.20, ch, fmt_int_up(total), 1)
            pdf.ln(ch)

        if include_total:
            pdf.set_x(x)
            pdf.cell(col_w * 0.44, ch, "", 1)
            pdf.cell(col_w * 0.18, ch, "", 1)
            pdf.set_font("Arial", "B", 8)
            pdf.cell(col_w * 0.18, ch, "TOTAL", 1)
            pdf.cell(col_w * 0.20, ch, fmt_int_up(table_total), 1)
            pdf.set_font("Arial", "", 8)
            pdf.ln(ch)

        heights[col] = pdf.get_y() + pad

    # Potatoes Cooked
    parma_meals = get_meals("Chicken Parma")
    lamb_souvlaki_meals = get_meals("Lamb Souvlaki")
    lemon_meals = get_meals("ROASTED LEMON CHICKEN & POTATOES", "ROASTED LEMON CHICKEN AND POTATOES")

    draw_cooked_check_table(
        "Potatoes Cooked",
        [
            ("Chicken Parma", parma_meals, 150),
            ("Lamb Souvlaki", lamb_souvlaki_meals, 140),
            ("Smashed Burger", get_meals("Smashed Burger"), 160),
            ("Sunday Roast Lamb", get_meals("Sunday Roast Lamb"), 100),
            ("Roasted Lemon Chicken", lemon_meals, 160),
        ],
        include_total=True,
    )

    # Italian Chicken
    draw_cooked_check_table(
        "Italian Chicken",
        [
            ("Chicken Parma", parma_meals, 120),
            ("Chicken Sweet Potato", get_meals("CHICKEN WITH SWEET POTATO AND BEANS"), 120),
        ],
        include_total=True,
    )

    # Normal Chicken
    draw_cooked_check_table(
        "Normal Chicken",
        [
            ("Butter Chicken", get_meals("Butter Chicken"), 123),
            ("Chicken Broccoli Pasta", get_meals("CHICKEN AND BROCCOLI PASTA"), 102),
            ("Chicken Mushroom Gnocchi", get_meals("CREAMY CHICKEN & MUSHROOM GNOCCHI", "CREAMY CHICKEN AND MUSHROOM GNOCCHI"), 80),
            ("Chicken Pesto Pasta", get_meals("Chicken Pesto Pasta"), 107),
            ("Thai Green Curry", get_meals("THAI GREEN CHICKEN CURRY", "THAI GREEN CURRY CHICKEN"), 115.36),
        ],
        include_total=True,
    )

    # Meat
    lamb_meals = get_meals("Lamb Souvlaki")
    lamb_total = lamb_meals * 111
    roast_lamb_meals = get_meals("Sunday Roast Lamb")
    cooked_lamb_total = lamb_total + roast_lamb_meals * 120

    draw_cooked_check_table(
        "Meat",
        [
            ("Cooked Lamb", lamb_meals + roast_lamb_meals, None, cooked_lamb_total),
            ("Mongolian", get_meals("MONGOLIAN BEEF"), 100),
            ("Steak", get_meals("STEAK WITH MUSHROOM SAUCE"), 80),
        ],
        include_total=False,
    )

    # Cooked meatballs are supplied as 21 individual meatballs per bag.
    meatball_meals = get_meals("Beef Meatballs")
    meatball_units = 3 * meatball_meals
    meatball_bags = (meatball_units + 19) // 21
    heights, col = ensure_space_in_group(heights, 3 * ch + pad, "Prepack Cooked Ingredient Checks")
    x = xpos[col]
    pdf.set_xy(x, heights[col])
    table_title(x, "Cooked Meatballs")
    table_headers(x, [("Ingredient", .32), ("Meals", .16), ("Units", .14),
                      ("Total", .18), ("Bags (21)", .21)])
    pdf.set_x(x)
    ingredient_cell(pdf, col_w * .32, ch, "prepack_room_section", "Cooked Meatballs", "Meatballs")
    for value, width in [(str(meatball_meals), .16), ("3", .14),
                         (str(meatball_units), .18), (str(meatball_bags), .21)]:
        pdf.cell(col_w * width, ch, value, 1)
    pdf.ln(ch)
    heights[col] = pdf.get_y() + pad

    # Roast Chicken
    moroccan_meals = get_meals("Moroccan Chicken", "MORROCAN CHICKEN", "Moroccan", "MORROCAN")

    draw_cooked_check_table(
        "Roast Chicken",
        [
            ("Moroccan Chicken", moroccan_meals, 140),
            ("Roasted Lemon Chicken", lemon_meals, 130),
        ],
        include_total=False,
    )

    end_group(heights)

    return pdf.get_y()
