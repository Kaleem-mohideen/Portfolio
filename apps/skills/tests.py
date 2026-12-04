from django.test import TestCase

from .models import Skill, SkillCategory, Technology


class SkillTests(TestCase):
    def test_technology_slug(self):
        self.assertEqual(Technology.objects.create(name="Scikit Learn").slug, "scikit-learn")

    def test_level_labels(self):
        category = SkillCategory.objects.create(name="Backend")
        cases = {95: "Expert", 75: "Advanced", 55: "Intermediate", 20: "Learning"}
        for level, label in cases.items():
            skill = Skill.objects.create(category=category, name=f"s{level}", proficiency=level)
            self.assertEqual(skill.level_label, label)
