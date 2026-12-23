decision_engine.py

Provides a Python-specific interface for the nondeterministic decision engine.

It translates Python data into valid Eff source code and delegates execution to eff_bridge.py.

Class: DecisionEngine

| Method        | Description |
| :---          | :---        |
| __init__()    | Loads the Eff engine source code and initializes the Eff interface. |
| to_eff_list() | Recursively converts Python lists and integers into Eff list syntax. |
| calculate()   | Validates the selected operation and strategy, generates Eff source code and executes it. |


## Configuration

- OPERATIONS: 
    - Maps supported operation names to Eff functions.
    - OPERATIONS = {
        "add": "add",
        "subtract": "substract",
        "multiply": "multiply",
        "divide": "divide"
    }
- STRATEGIES: 
    - Maps supported decision strategies to Eff handlers.
    - STRATEGIES = {
        "first": "choose_first",
        "last": "choose_last",
        "all": "choose_all",
        "max": "choose_max",
        "min": "choose_min",
        "random": "choose_random"
    }

The module uses predefined mappings to prevent arbitrary source code from being inserted through operation and strategy names.