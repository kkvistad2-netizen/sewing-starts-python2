# Author: Kendra
# Course: Python 2 - Data Essentials
# File: main.py
# Purpose: Main menu for Sewing Starts - matches fabrics with nltk, shows saved
#          guides, and adds bold new upcycling ideas to Final.db.

from nltk.tokenize import RegexpTokenizer
from db import initialize_database, fetch_all_guides, insert_guide
from models import check_warm_coat_combo

tokenizer = RegexpTokenizer(r"[a-zA-Z]+")


def show_menu():
    print("\n=== Sewing Starts ===")
    print("1. Dig through your stash (tell me what fabric or clothes you have)")
    print("2. Browse the whole sewing spellbook (view all saved guides)")
    print("3. Add a brand-new fabric treasure to the stash")
    print("4. Pack up the sewing kit (Quit)")


def check_user_fabric(guides_list):
    phrase = input("\nWhat fabric, clothes, or mystery scraps are we working with today? ").strip()
    if phrase == "":
        print("Oops, nothing typed! Throw something at me - like 'I have a flat sheet' or 'I have an old quilt'!")
        return

    words = tokenizer.tokenize(phrase.lower())
    matched_guides = []

    for guide in guides_list:
        if guide.keyword in words:
            matched_guides.append(guide)

    print("\nYou brought to the table: " + phrase)

    if len(matched_guides) == 0:
        print("Hmm, that fabric isn't in my stash notes yet - which just means it's uncharted territory! Add it in option 3.")
        return

    for guide in matched_guides:
        print("\n----------------------------------------")
        print(guide.get_summary())

    combo_note = check_warm_coat_combo(matched_guides)
    if combo_note != "":
        print("\n****************************************")
        print(combo_note)
        print("****************************************")


def view_all_guides(guides_list):
    if len(guides_list) == 0:
        print("\nThe sewing basket is empty right now!")
        return

    print("\n=== Everything in the Sewing Stash ===")
    for guide in guides_list:
        print("\n----------------------------------------")
        print(guide.get_summary())


def add_new_guide():
    print("\n=== Add a New Fabric Treasure ===")
    keyword = input("Keyword (one magic word like 'denim' or 'flannel'): ").strip().lower()
    material_name = input("Material name (e.g., 'Old Denim Jeans'): ").strip()
    fabric_notes = input("Why it works / warmth & weight notes: ").strip()
    recommended_projects = input("What wonderful thing can you make with it?: ").strip()
    scrap_ideas = input("How to rescue the leftover scraps: ").strip()
    combo_tip = input("Any layering/combo tip (optional, press Enter to skip): ").strip()

    if keyword == "" or material_name == "" or fabric_notes == "" or recommended_projects == "" or scrap_ideas == "":
        print("Hold up - fill in the keyword, material name, notes, projects, and scrap ideas so future-you has the full recipe!")
        return

    try:
        insert_guide(keyword, material_name, fabric_notes, recommended_projects, scrap_ideas, combo_tip)
        print("Tucked '" + material_name + "' (" + keyword + ") safely into Final.db!")
    except Exception as err:
        print("Couldn't save that one (maybe '" + keyword + "' is already in your stash?): " + str(err))


def main():
    initialize_database()
    print("Welcome to Sewing Starts! Turning thrift finds, hand-me-downs, and forgotten scraps into something downright magical.")

    while True:
        guides_list = fetch_all_guides()
        show_menu()
        choice = input("Pick an option (1-4): ").strip()

        if choice == "1":
            check_user_fabric(guides_list)
        elif choice == "2":
            view_all_guides(guides_list)
        elif choice == "3":
            add_new_guide()
        elif choice == "4":
            print("Happy sewing! Go make something cozy, bold, and unapologetically yours.")
            break
        else:
            print("Not on the pattern! Pick 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
