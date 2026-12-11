# Author: Kendra
# Course: Python 2 - Data Essentials
# File: db.py
# Purpose: Connects to Final.db, sets up the fabric_guides table, loads guides into
#          a list with SELECT, and adds new sewing ideas with INSERT.

import sqlite3
from models import FabricGuide

DB_NAME = "Final.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    # Create the table if this is the first time running the program
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS fabric_guides (
            guide_id INTEGER PRIMARY KEY AUTOINCREMENT,
            keyword TEXT NOT NULL UNIQUE,
            material_name TEXT NOT NULL,
            fabric_notes TEXT NOT NULL,
            recommended_projects TEXT NOT NULL,
            scrap_ideas TEXT NOT NULL,
            combo_tip TEXT NOT NULL
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM fabric_guides")
    row_count = cursor.fetchone()[0]

    # Seed starter guides so there are fun ideas right away
    if row_count == 0:
        starter_guides = [
            (
                "sheet",
                "Flat Bed Sheet",
                "A blank canvas with lots of yardage - ready to turn into something cheerful and new!",
                "Shirts, dresses, underwear, pants, or lightweight linings",
                "Bias tape, pocket bags, drawstring casings, or quilt backing",
                "Layer a flat sheet with an old quilt and an old towel for a warm winter coat."
            ),
            (
                "quilt",
                "Old Quilt",
                "Cozy, storied, and full of warmth - proof that well-loved pieces still have magic left.",
                "Winter coat, warm winter pajamas, hat and mittens",
                "Mitten cuffs, ear warmers, patch repairs, or mug cozies",
                "Line an old quilt with an old towel and a flat sheet for a VERY warm winter coat."
            ),
            (
                "shirt",
                "Oversized Shirt",
                "Halfway there with ready-made hems, buttons, or seams waiting for a second act.",
                "Take it in for a fitted shirt, or remake it into a skirt, face mask, or underwear",
                "Use the extra trimmed fabric to line gloves, make cuffs, or patch worn spots",
                "Pair with a flat sheet or thin knit for easy layering."
            ),
            (
                "towel",
                "Old Towel",
                "Soft, sturdy, and ready to bring extra comfort wherever it lands.",
                "Coat lining/insulation, bath wrap, or heavy-duty potholders",
                "Washcloths, cleaning rags, or warm liners inside winter gloves",
                "Sandwich an old towel between an old quilt and a flat sheet for serious cold-weather warmth."
            )
        ]

        cursor.executemany("""
            INSERT INTO fabric_guides (
                keyword, material_name, fabric_notes,
                recommended_projects, scrap_ideas, combo_tip
            ) VALUES (?, ?, ?, ?, ?, ?)
        """, starter_guides)

    conn.commit()
    conn.close()


def fetch_all_guides():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT guide_id, keyword, material_name, fabric_notes,
               recommended_projects, scrap_ideas, combo_tip
        FROM fabric_guides
        ORDER BY material_name ASC
    """)
    rows = cursor.fetchall()
    conn.close()

    guides_list = []
    for row in rows:
        guide = FabricGuide(
            row[0],
            row[1],
            row[2],
            row[3],
            row[4],
            row[5],
            row[6]
        )
        guides_list.append(guide)

    return guides_list


def insert_guide(keyword, material_name, fabric_notes,
                 recommended_projects, scrap_ideas, combo_tip=""):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO fabric_guides (
            keyword, material_name, fabric_notes,
            recommended_projects, scrap_ideas, combo_tip
        ) VALUES (?, ?, ?, ?, ?, ?)
    """, (
        keyword.lower().strip(),
        material_name.strip(),
        fabric_notes.strip(),
        recommended_projects.strip(),
        scrap_ideas.strip(),
        combo_tip.strip()
    ))

    conn.commit()
    conn.close()
