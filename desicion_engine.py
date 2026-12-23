from pathlib import Path
from eff_bridge import Eff

class DecisionEngine:
    OPERATIONS = {
        "add": "add",
        "subtract": "substract",
        "multiply": "multiply",
        "divide": "divide"
    }

    STRATEGIES = {
        "first": "choose_first",
        "last": "choose_last",
        "all": "choose_all",
        "max": "choose_max",
        "min": "choose_min",
        "random": "choose_random"
    }

    def __init__(self, path="Engine/engine.eff"):
        self.eff = Eff()
        self.source = Path(path).read_text(encoding="utf-8")

    def to_eff_list(self, values):
        if isinstance(values, list):
            return "[" + "; ".join(
                self.to_eff_list(value) for value in values
            ) + "]"

        if type(values) is int:
            return str(values)

        raise TypeError("Unsupported type")

    def calculate(self, operation, strategy, options):

        if operation not in self.OPERATIONS:
            raise ValueError("Unknown operation")

        if strategy not in self.STRATEGIES:
            raise ValueError("Unknown strategy")

        operation = self.OPERATIONS[operation]
        handler = self.STRATEGIES[strategy]
        options = self.to_eff_list(options)

        code = self.source + f"""
;;
let result =
    with {handler} handle
        calculate {operation} {options}
;;
"""

        return self.eff.run_code(code)