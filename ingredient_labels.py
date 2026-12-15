"""Approved ingredient display names, scoped by renderer and table.

Calculations use unchanged recipe / component keys. This registry is consulted
only when rendering ingredient cells; it must never be used for aggregation,
meal names, recipe keys, quantities, aliases or historical data.
"""

DISPLAY_NAMES = {
    ('bulk_section', 'Beef Burrito Mix', 'Black Beans'): 'Cooked Black Beans',
    ('bulk_section', 'Beef Burrito Mix', 'Corn'): 'Whole Sweet Corn Kernels',
    ('bulk_section', 'Beef Burrito Mix', 'Rice'): 'Rice Basmati',
    ('bulk_section', 'Beef Burrito Mix', 'Salsa'): 'Sauce Salsa Mild Chunky Salsa',
    ('bulk_section', 'Creamy Fettuccine', 'Steamed Broccoli'): 'Steamed Broccoli Florets',
    ('bulk_section', 'Fettuccine Order', 'Fettuccine'): 'Pasta Fettuccine #12',
    ('bulk_section', 'Fettuccine Order', 'Oil'): 'Vegetable Oil GEO',
    ('bulk_section', 'Fettuccine Order', 'Raw Fettuccine'): 'Raw Pasta Fettuccine #12',
    ('bulk_section', 'Green Beans', 'Green Beans'): 'Baby Beans Whole',
    ('bulk_section', 'Lamb Marinate', 'Baking Soda'): 'Sodium Bicarbonate',
    ('bulk_section', 'Lamb Marinate', 'Lamb Shoulder'): 'Lamb Shoulder Boneless',
    ('bulk_section', 'Lamb Marinate', 'Oil'): 'Vegetable Oil GEO',
    ('bulk_section', 'Lamb Marinate', 'Oregano'): 'Oregano Blend',
    ('bulk_section', 'Lamb Onion Marinated', 'Paprika'): 'Paprika Sweet',
    ('bulk_section', 'Lamb Onion Marinated', 'Parsley'): 'Parsley Continental',
    ('bulk_section', 'Lamb Onion Marinated', 'Red Onion'): 'Onions Red Peeled',
    ('bulk_section', 'Moroccan Chicken', 'Chicken'): 'RAW-Breast Fillet Marinated Roast Mix',
    ('bulk_section', 'Moroccan Chicken', 'Lemon Juice'): 'Juice Lemon',
    ('bulk_section', 'Moroccan Chicken', 'Oil'): 'Vegetable Oil GEO',
    ('bulk_section', 'Penne Order', 'Oil'): 'Vegetable Oil GEO',
    ('bulk_section', 'Penne Order', 'Penne'): 'Pasta Penne #18',
    ('bulk_section', 'Penne Order', 'Raw Penne'): 'Raw Pasta Penne #18',
    ('bulk_section', 'Rice Order', 'Rice'): 'Rice Basmati',
    ('bulk_section', 'Roasted Lemon Potatoes', 'Oil'): 'Vegetable Oil GEO',
    ('bulk_section', 'Roasted Lemon Potatoes', 'Potatoes'): 'Potato Wedges Skin On',
    ('bulk_section', 'Roasted Lemon Potatoes', 'Salt'): 'Salt Cooking',
    ('bulk_section', 'Roasted Parma Potatoes', 'Oil'): 'Vegetable Oil GEO',
    ('bulk_section', 'Roasted Parma Potatoes', 'Roasted Potatoes'): 'Potato Wedges Skin On',
    ('bulk_section', 'Roasted Parma Potatoes', 'Spices Mix'): 'Parma Potato Spices Home Made (CEA)',
    ('bulk_section', 'Roasted Thai Potatoes', 'Potato'): 'Potatoes Peeled and Diced 20mm',
    ('bulk_section', 'Roasted Thai Potatoes', 'Salt'): 'Salt Cooking',
    ('bulk_section', 'Spaghetti Order', 'Oil'): 'Vegetable Oil GEO',
    ('bulk_section', 'Spaghetti Order', 'Raw Spaghetti'): 'Raw Pasta Spaghetti #5',
    ('bulk_section', 'Spaghetti Order', 'Spaghetti'): 'Pasta Spaghetti #5',
    ('bulk_section', 'Steak', 'Baking Soda'): 'Sodium Bicarbonate',
    ('bulk_section', 'Steak', 'Oil'): 'Vegetable Oil GEO',
    ('bulk_section', 'Steak', 'Steak'): 'RAW-Beef Topside Strips 5mm',
    ('bulk_section', 'Sunday Roast Vegetables', 'Roast Diced Pumpkin'): 'Pumpkin Peeled Chunks 30mm',
    ('chicken_mixing_section', 'Broccoli Pasta', 'Chicken'): 'CKD-Breast Fillet Marinated Normal Mix',
    ('chicken_mixing_section', 'Broccoli Pasta', 'Sauce'): 'Broccoli Sauce',
    ('chicken_mixing_section', 'Butter Chicken', 'Chicken'): 'CKD-Breast Fillet Marinated Normal Mix',
    ('chicken_mixing_section', 'Butter Chicken', 'Sauce'): 'Butter Sauce',
    ('chicken_mixing_section', 'Gnocchi', 'Chicken'): 'CKD-Breast Fillet Marinated Normal Mix',
    ('chicken_mixing_section', 'Gnocchi', 'Gnocchi'): 'Potato Gnocchi Frozen',
    ('chicken_mixing_section', 'Gnocchi', 'Spinach'): 'Spinach Baby',
    ('chicken_mixing_section', 'Pesto', 'Chicken'): 'CKD-Breast Fillet Marinated Normal Mix',
    ('chicken_mixing_section', 'Pesto', 'Sauce'): 'Pesto Sauce',
    ('chicken_mixing_section', 'Thai', 'Chicken'): 'CKD-Breast Fillet Marinated Normal Mix',
    ('chicken_mixing_section', 'Thai', 'Sauce'): 'Thai Green Sauce',
    ('fridge_section', 'Beef Burrito Mix', 'Black Beans'): 'Cooked Black Beans',
    ('fridge_section', 'Beef Burrito Mix', 'Corn'): 'Whole Sweet Corn Kernels',
    ('fridge_section', 'Beef Burrito Mix', 'Rice'): 'Rice Basmati',
    ('fridge_section', 'Beef Burrito Mix', 'Salsa'): 'Sauce Salsa Mild Chunky Salsa',
    ('fridge_section', 'Chicken Pesto Sundried', 'Sundried Tomatos'): 'Tomato Sundried Strips',
    ('fridge_section', 'Parma Mix', 'Mozzarella Cheese'): 'Mozzarella Shredded',
    ('fridge_section', 'Parma Mix', 'Napoli Sauce'): 'Thickened Napolitana Sauce Chilled',
    ('fridge_section', 'Sauces to Prepare', 'LEMON'): 'Lemon Sauce',
    ('fridge_section', 'Sauces to Prepare', 'MEATBALLS'): 'Meatballs Sauce',
    ('fridge_section', 'Sauces to Prepare', 'MONGOLIAN'): 'Mongolian Sauce',
    ('fridge_section', 'Sauces to Prepare', 'MUSHROOM'): 'Mushroom Sauce',
    ('meat_veg_section', 'Meat Order', 'RAW ITALIAN CHICKEN'): 'RAW-Breast Fillet Marinated Italian Mix',
    ('meat_veg_section', 'Meat Order', 'RAW NORMAL CHICKEN'): 'RAW-Breast Fillet Marinated Normal Mix',
    ('meat_veg_section', 'Meat Order', 'RAW ROAST CHICKEN'): 'RAW-Breast Fillet Marinated Roast Mix',
    ('meat_veg_section', 'Veg Prep', '10MM DICED CARROT'): 'Carrots Peeled & Diced 10mm',
    ('meat_veg_section', 'Veg Prep', '20MM DICED CARROT'): 'Carrots Peeled & Diced 20mm',
    ('meat_veg_section', 'Veg Prep', '20MM DICED POTATO (LEBO)'): 'Potatoes Peeled and Diced 20mm (Lebo)',
    ('meat_veg_section', 'Veg Prep', '20MM THAI POTATO'): 'Potatoes Peeled and Diced 20mm (Thai)',
    ('meat_veg_section', 'Veg Prep', '30MM DICED PUMPKIN'): 'Pumpkin Peeled Chunks 30mm',
    ('meat_veg_section', 'Veg Prep', '30MM MONGOLIAN CAPSICUM'): 'Capsicum Red Chunky Cut 30mm (Mongolian)',
    ('meat_veg_section', 'Veg Prep', '30MM MONGOLIAN ONION'): 'Onions Brown Chunky Cut 30mm (Mongolian)',
    ('meat_veg_section', 'Veg Prep', 'BROCCOLI'): 'Broccoli Florets',
    ('meat_veg_section', 'Veg Prep', 'LEMON POTATO WEDGES'): 'Potato Wedges Skin On (Lemon)',
    ('meat_veg_section', 'Veg Prep', 'PARMA POTATO WEDGES'): 'Potato Wedges Skin On (Parma)',
    ('meat_veg_section', 'Veg Prep', 'PARSLEY'): 'Parsley Continental',
    ('meat_veg_section', 'Veg Prep', 'RED ONION'): 'Onions Red Peeled',
    ('meat_veg_section', 'Veg Prep', 'SPINACH'): 'Spinach Baby',
    ('prepack_room_section', 'Beef Burrito', 'Black Beans'): 'Cooked Black Beans',
    ('prepack_room_section', 'Beef Burrito', 'Corn'): 'Whole Sweet Corn Kernels',
    ('prepack_room_section', 'Beef Burrito', 'Rice'): 'Rice Basmati',
    ('prepack_room_section', 'Beef Burrito', 'Salsa'): 'Sauce Salsa Mild Chunky Salsa',
    ('prepack_room_section', 'Broccoli Pasta', 'Chicken'): 'CKD-Breast Fillet Marinated Normal Mix',
    ('prepack_room_section', 'Broccoli Pasta', 'Sauce'): 'Broccoli Sauce',
    ('prepack_room_section', 'Burger Cheese', 'High Melt Cheese'): 'Cheese Hi-Melt Burger Slices',
    ('prepack_room_section', 'Burger Sauce', 'Burger Sauce Container'): 'Burger Sauce (Container)',
    ('prepack_room_section', 'Butter Chicken', 'Chicken'): 'CKD-Breast Fillet Marinated Normal Mix',
    ('prepack_room_section', 'Butter Chicken', 'Peas'): 'Peas Green',
    ('prepack_room_section', 'Butter Chicken', 'Rice'): 'Rice Basmati',
    ('prepack_room_section', 'Butter Chicken', 'Sauce'): 'Butter Sauce',
    ('prepack_room_section', 'Chicken Pesto Sundried', 'Sundried Tomatos'): 'Tomato Sundried Strips',
    ('prepack_room_section', 'Cooked Meatballs', 'Meatballs'): 'Beef Meatballs Plain',
    ('prepack_room_section', 'Gnocchi', 'Chicken'): 'CKD-Breast Fillet Marinated Normal Mix',
    ('prepack_room_section', 'Gnocchi', 'Gnocchi'): 'Potato Gnocchi Frozen',
    ('prepack_room_section', 'Gnocchi', 'Sauce'): 'Mushroom Sauce',
    ('prepack_room_section', 'Gnocchi', 'Spinach'): 'Spinach Baby',
    ('prepack_room_section', 'Green Beans', 'Green Beans'): 'Baby Beans Whole',
    ('prepack_room_section', 'Lamb Sauce', 'Salt'): 'Salt Cooking',
    ('prepack_room_section', 'Meat', 'Cooked Lamb'): 'Lamb Shoulder Boneless (Cooked)',
    ('prepack_room_section', 'Meat', 'Mongolian'): 'CKD-Beef Topside Strips 5mm (Mongolian)',
    ('prepack_room_section', 'Meat', 'Steak'): 'CKD-Beef Topside Strips 5mm (Steak)',
    ('prepack_room_section', 'Meat to Get Ready', 'Burrito Bowl'): 'Burrito Meat',
    ('prepack_room_section', 'Meat to Get Ready', 'Chow Mein'): 'Chow Mein Meat',
    ('prepack_room_section', 'Meat to Get Ready', 'Meat Burger Sauce'): 'Beef Burger Meat',
    ('prepack_room_section', 'Meat to Get Ready', "Shepherd's Pie"): "Shepherd's Pie Meat",
    ('prepack_room_section', 'Meat to Get Ready', 'Spaghetti Bolognese'): 'Bolognese Sauce',
    ('prepack_room_section', 'Parma Cheese', 'Mozzarella Cheese'): 'Mozzarella Shredded',
    ('prepack_room_section', 'Pesto', 'Chicken'): 'CKD-Breast Fillet Marinated Normal Mix',
    ('prepack_room_section', 'Pesto', 'Sauce'): 'Pesto Sauce',
    ('prepack_room_section', 'Sauces to Get Ready', 'Chunky Salsa'): 'Sauce Salsa Mild Chunky Salsa',
    ('prepack_room_section', 'Sauces to Get Ready', 'Lemon'): 'Lemon Sauce',
    ('prepack_room_section', 'Sauces to Get Ready', 'Meatballs'): 'Meatballs Sauce',
    ('prepack_room_section', 'Sauces to Get Ready', 'Mongolian'): 'Mongolian Sauce',
    ('prepack_room_section', 'Sauces to Get Ready', 'Moroccan Chickpeas'): 'Moroccan Chickpeas Mix',
    ('prepack_room_section', 'Sauces to Get Ready', 'Mushroom'): 'Mushroom Sauce',
    ('prepack_room_section', 'Sauces to Get Ready', 'Napoli Sauce'): 'Thickened Napolitana Sauce Chilled',
    ('prepack_room_section', 'Thai', 'Chicken'): 'CKD-Breast Fillet Marinated Normal Mix',
    ('prepack_room_section', 'Thai', 'Sauce'): 'Thai Green Sauce',
    ('prepack_room_section', 'White Mashed Potato', 'White Mashed Potato'): 'White Potato Mash Seasoned Chilled',
    ('recipes_section', 'Beef Burrito Bowl', 'Beef Mince'): 'RAW-Beef Mince Home Made CEA',
    ('recipes_section', 'Beef Burrito Bowl', 'Beef Stock'): 'Beef Stock Powder',
    ('recipes_section', 'Beef Burrito Bowl', 'Salt'): 'Salt Cooking',
    ('recipes_section', 'Beef Burrito Bowl', 'Taco Seasoning'): 'Seasoning Taco',
    ('recipes_section', 'Beef Burrito Bowl', 'Vegetable Oil'): 'Vegetable Oil GEO',
    ('recipes_section', 'Beef Chow Mein', 'Beef Mince'): 'RAW-Beef Mince Home Made CEA',
    ('recipes_section', 'Beef Chow Mein', 'Cabbage'): 'Cabbage Green Diced 5mm',
    ('recipes_section', 'Beef Chow Mein', 'Oil'): 'Vegetable Oil GEO',
    ('recipes_section', 'Beef Chow Mein', 'Oyster Sauce'): 'Sauce Oyster',
    ('recipes_section', 'Beef Chow Mein', 'Salt'): 'Salt Cooking',
    ('recipes_section', 'Beef Chow Mein', 'Soy Sauce'): 'Sauce Soy',
    ('recipes_section', 'Beef Lasagna', 'Bolognese'): 'Bolognese Sauce',
    ('recipes_section', 'Beef Lasagna', 'Lasange Sheets'): 'Pasta Lasagna Instant #100',
    ('recipes_section', 'Beef Lasagna', 'Napoli Sauce'): 'Thickened Napolitana Sauce Chilled',
    ('recipes_section', 'Beef Meatballs', 'Mince'): 'RAW-Beef Mince Home Made CEA',
    ('recipes_section', 'Beef Meatballs', 'Parsley'): 'Parsley Continental',
    ('recipes_section', 'Beef Meatballs', 'Salt'): 'Salt Cooking',
    ('recipes_section', 'Butter Chicken', 'Chicken'): 'RAW-Breast Fillet Marinated Normal Mix',
    ('recipes_section', 'Butter Chicken', 'Peas'): 'Peas Green',
    ('recipes_section', 'Butter Chicken', 'Rice'): 'Rice Basmati',
    ('recipes_section', 'Chicken Parma', 'Chicken'): 'RAW-Breast Fillet Marinated Italian Mix',
    ('recipes_section', 'Chicken Pesto Pasta', 'Chicken'): 'RAW-Breast Fillet Marinated Normal Mix',
    ('recipes_section', 'Chicken Pesto Pasta', 'Penne'): 'Pasta Penne #18',
    ('recipes_section', 'Chicken Pesto Pasta', 'Sundried Tomatoes'): 'Tomato Sundried Strips',
    ('recipes_section', 'Chicken and Broccoli Pasta', 'Broccoli'): 'Broccoli Florets',
    ('recipes_section', 'Chicken and Broccoli Pasta', 'Chicken'): 'RAW-Breast Fillet Marinated Normal Mix',
    ('recipes_section', 'Chicken and Broccoli Pasta', 'Penne'): 'Pasta Penne #18',
    ('recipes_section', 'Chicken with Sweet Potato and Beans', 'Beans'): 'Baby Beans Whole',
    ('recipes_section', 'Chicken with Sweet Potato and Beans', 'Chicken'): 'RAW-Breast Fillet Marinated Italian Mix',
    ('recipes_section', 'Creamy Chicken & Mushroom Gnocchi', 'Gnocchi'): 'Potato Gnocchi Frozen',
    ('recipes_section', 'Creamy Chicken & Mushroom Gnocchi', 'Sauce'): 'Mushroom Sauce',
    ('recipes_section', 'Creamy Chicken & Mushroom Gnocchi', 'Spinach'): 'Spinach Baby',
    ('recipes_section', 'Lamb Souvlaki', 'Lamb Shoulder'): 'Lamb Shoulder Boneless',
    ('recipes_section', 'Lamb Souvlaki', 'Potatoes'): 'Potato Wedges Skin On',
    ('recipes_section', 'Lebanese Beef Stew', 'Carrot'): 'Carrots Peeled & Diced 10mm',
    ('recipes_section', 'Lebanese Beef Stew', 'Chuck Diced'): 'RAW-Diced Beef 20x20mm',
    ('recipes_section', 'Lebanese Beef Stew', 'Oil'): 'Vegetable Oil GEO',
    ('recipes_section', 'Lebanese Beef Stew', 'Peas'): 'Peas Green',
    ('recipes_section', 'Lebanese Beef Stew', 'Potato'): 'Potatoes Peeled and Diced 20mm',
    ('recipes_section', 'Lebanese Beef Stew', 'Rice'): 'Rice Basmati',
    ('recipes_section', 'Lebanese Beef Stew', 'Salt'): 'Salt Cooking',
    ('recipes_section', 'Mongolian Beef', 'Baking Soda'): 'Sodium Bicarbonate',
    ('recipes_section', 'Mongolian Beef', 'Capsicum'): 'Capsicum Red Chunky Cut 30mm',
    ('recipes_section', 'Mongolian Beef', 'Onion'): 'Onions Brown Chunky Cut 30mm',
    ('recipes_section', 'Mongolian Beef', 'Rice'): 'Rice Basmati',
    ('recipes_section', 'Mongolian Beef', 'Soy Sauce'): 'Sauce Soy',
    ('recipes_section', 'Mongolian Beef', 'Topside Steak'): 'RAW-Beef Topside Strips 5mm',
    ('recipes_section', 'Moroccan Chicken', 'Chicken'): 'RAW-Breast Fillet Marinated Roast Mix',
    ('recipes_section', 'Moroccan Chicken / Chickpea Recipe', 'Chickpeas'): 'Cooked Chickpeas',
    ('recipes_section', 'Moroccan Chicken / Chickpea Recipe', 'Mix Spices'): 'Moroccan Mix Spices Home Made (CEA)',
    ('recipes_section', 'Moroccan Chicken / Chickpea Recipe', 'Oil'): 'Vegetable Oil GEO',
    ('recipes_section', "Shepherd's Pie", 'Beef Mince'): 'RAW-Beef Mince Home Made CEA',
    ('recipes_section', "Shepherd's Pie", 'Beef Stock'): 'Beef Stock Powder',
    ('recipes_section', "Shepherd's Pie", 'Mushroom'): 'Mushroom Diced 20mm',
    ('recipes_section', "Shepherd's Pie", 'Napoli Sauce'): 'Thickened Napolitana Sauce Chilled',
    ('recipes_section', "Shepherd's Pie", 'Oil'): 'Vegetable Oil GEO',
    ('recipes_section', "Shepherd's Pie", 'Peas'): 'Peas Green',
    ('recipes_section', "Shepherd's Pie", 'Salt'): 'Salt Cooking',
    ('recipes_section', 'Spaghetti Bolognese', 'Beef Mince'): 'RAW-Beef Mince Home Made CEA',
    ('recipes_section', 'Spaghetti Bolognese', 'Beef Stock'): 'Beef Stock Powder',
    ('recipes_section', 'Spaghetti Bolognese', 'Crushed Tomatoes'): 'Tomato Crushed Pouch',
    ('recipes_section', 'Spaghetti Bolognese', 'Napoli Sauce'): 'Thickened Napolitana Sauce Chilled',
    ('recipes_section', 'Spaghetti Bolognese', 'Salt'): 'Salt Cooking',
    ('recipes_section', 'Spaghetti Bolognese', 'Vegetable Oil'): 'Vegetable Oil GEO',
    ('recipes_section', 'Steak with Mushroom Sauce', 'Topside Steak'): 'RAW-Beef Topside Strips 5mm',
    ('recipes_section', 'Thai Green Chicken Curry', 'Chicken'): 'RAW-Breast Fillet Marinated Normal Mix',
    ('recipes_section', 'Thai Green Chicken Curry', 'Rice'): 'Rice Basmati',
    ('sauces_section', 'Lamb Sauce', 'Salt'): 'Salt Cooking',
    ('sauces_section', 'Thai Sauce', 'Coconut Cream'): 'Coconut Cream 24% Fat Organic',
    ('sauces_section', 'Thai Sauce', 'Green Curry Paste'): 'Paste Green Curry',
}


def ingredient_cell(pdf, w, h, renderer, table, name, legacy_limit=None):
    """Draw a display-only ingredient label in an unchanged-height table cell.

    Unapproved entries keep their original rendering. Approved descriptions are
    printed in full, wrapping into two lines rather than truncating identifiers.
    """
    key = (renderer, table, str(name))
    text = DISPLAY_NAMES.get(key)
    if text is None:
        old_text = str(name)
        if legacy_limit is not None:
            old_text = old_text[:legacy_limit]
        pdf.cell(w, h, old_text, 1)
        return

    original_size = pdf.font_size_pt
    available = w - 2 * pdf.c_margin
    if pdf.get_string_width(text) <= available:
        pdf.cell(w, h, text, 1)
        return

    def split_lines():
        lines = []
        line = ""
        for word in text.split():
            trial = (line + " " + word).strip()
            if line and pdf.get_string_width(trial) > available:
                lines.append(line)
                line = word
            else:
                line = trial
        if line:
            lines.append(line)
        return lines

    # Two lines at the largest usable font, with a 7pt minimum for readability.
    # The caller reserves sufficient column width for all approved labels.
    for size in (original_size, 7.5, 7):
        pdf.set_font_size(min(original_size, size))
        lines = split_lines()
        if len(lines) <= 2 and all(pdf.get_string_width(line) <= available for line in lines):
            break
    else:
        pdf.set_font_size(original_size)
        raise ValueError(f"Ingredient label cannot fit the table: {text}")

    x, y = pdf.get_x(), pdf.get_y()
    pdf.rect(x, y, w, h)
    line_h = h / len(lines)
    for i, line in enumerate(lines):
        pdf.set_xy(x, y + i * line_h)
        pdf.cell(w, line_h, line)
    pdf.set_xy(x + w, y)
    pdf.set_font_size(original_size)
