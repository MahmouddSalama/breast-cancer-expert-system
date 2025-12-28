from ruls import RULS
class BreastCancerExpertSystem:
    def __init__(self):
        self.facts = {}
        self.knowledge_base = self.build_knowledge_base()

    def ask_question(self, question, fact, answer=None):
        if fact not in self.facts:
           
            self.facts[fact] = (answer == 'yes')
        return self.facts[fact]

    def build_knowledge_base(self):
        return RULS

    def evaluate(self, answers):
        result = "Unable to determine based on the provided data."
        for rule in self.knowledge_base:
            conditions_met = True
            for condition in rule["if"]:
                fact_name, expected_value = condition

                
                answer = answers.get(fact_name, None)
                if answer is None or self.ask_question(f"Do you have {fact_name.replace('_', ' ')}?", fact_name, answer) != expected_value:
                    conditions_met = False
                    break

            if conditions_met:
                result = f"Prediction: {rule['then'].replace('_', ' ').capitalize()}"
                break
        return result
