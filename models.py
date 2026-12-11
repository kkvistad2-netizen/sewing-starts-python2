# Author: Kendra
# Course: Python 2 - Data Essentials
# File: models.py
# Purpose: Holds the FabricGuide class and checks for my favorite warm coat combo.


class FabricGuide:
    def __init__(self, guide_id, keyword, material_name, fabric_notes,
                 recommended_projects, scrap_ideas, combo_tip=""):
        self.guide_id = guide_id
        self.keyword = keyword.lower().strip()
        self.material_name = material_name
        self.fabric_notes = fabric_notes
        self.recommended_projects = recommended_projects
        self.scrap_ideas = scrap_ideas
        self.combo_tip = combo_tip

    def get_summary(self):
        summary = "Material: " + self.material_name + " (keyword: " + self.keyword + ")\n"
        summary += "Why it works: " + self.fabric_notes + "\n"
        summary += "What you can make: " + self.recommended_projects + "\n"
        summary += "Don't waste the scraps: " + self.scrap_ideas
        if self.combo_tip != "":
            summary += "\nLayering idea: " + self.combo_tip
        return summary


def check_warm_coat_combo(matched_list):
    found_keywords = []
    for guide in matched_list:
        found_keywords.append(guide.keyword)

    if "quilt" in found_keywords and "towel" in found_keywords and "sheet" in found_keywords:
        return "Warm coat combo: An old quilt lined with an old towel and a flat sheet makes a VERY warm coat - I used to make these growing up!"
    return ""
