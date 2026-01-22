from app.models.simplification_rule_model import SimplificationRuleModel

class SimplifierService:
    def __init__(self):
        self.rule_model = SimplificationRuleModel()

    def simplify(self, text: str) -> str:
        rules = self.rule_model.get_all()
        result = text

        for rule in rules:
            pattern = rule["pattern"]
            replacement = rule["replacement"] or ""

            result = result.replace(pattern, replacement)

        # rapikan spasi berlebih
        result = " ".join(result.split())
        return result
