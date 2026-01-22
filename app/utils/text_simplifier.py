from app.models.dictionary_models import DictionaryModel
from app.models.rules_models import RulesModel

class TextSimplifier:
    def __init__(self, rules):
        self.rules = rules

        print("JUMLAH RULE:", len(self.rules))
        print("CONTOH RULE:", self.rules[:3])

    def simplify(self, text):
        result = text

        for rule in self.rules:
            pattern = rule["pattern"]
            replacement = rule["replacement"] or ""

            if pattern in result:
                print("MATCH:", pattern, "→", replacement)

            result = result.replace(pattern, replacement)

        return " ".join(result.split())
