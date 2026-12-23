Serves as an example entry point for using the decision engine from Python.

It demonstrates how to configure a calculation, select a decision strategy, provide decision groups and retrieve the result.

## Requirements

- Python 3

- Installed Eff interpreter (shown in the README)

- Eff executable available through PATH or a configured executable path

No additional Python packages are required.

## Usage

### Using Eff directly

```eff
let result =
  with choose_all handle
    calculate add [[1; 2]; [10; 20]]
;;
````

Expected calculation result:
```eff
[Success 11; Success 21; Success 12; Success 22]
````

### Using the generic Python interface

Execute an existing Eff file:

```eff
from eff_bridge import Eff

eff = Eff()

result = eff.run_file("Engine/engine.eff")

print(result.stdout)
````

Execute Eff source code directly:

```eff
result = eff.run_code("""
    let add a b = a + b
    let result = add 10 20
    ;;
""")

print(result.stdout)
````

Pass data through standard input:
```eff
result = eff.run_file(
    "example.eff",
    input_data="Hello from Python\n"
)
```
The Eff program must explicitly read the provided input.

### Using the Decision Engine from Python

```eff
from decision_engine import DecisionEngine

engine = DecisionEngine()

result = engine.calculate(
    operation="divide",
    strategy="all",
    options=[[1, 2], [1, 0]]
)

print(result.stdout)
```
Expected calculation result:
```eff
[
    Success 1;
    Error "Cannot divide by zero";
    Success 2;
    Error "Cannot divide by zero"
]
```
### Supported Operations

- add

- subtract

- multiply

- divide

### Supported Strategies

- first

- last

- all

- max

- min

- random

## Architecture
```
Python Application
        |
        v
DecisionEngine
        |
        | Generated Eff source code
        v
Eff Bridge
        |
        | Subprocess
        v
Eff Interpreter
        |
        v
Nondeterministic Decision Engine
```
The decision engine, the generic interpreter interface and the application-specific Python interface are intentionally separated.

### Limitations

- Calculation operations currently use integers.

- Exhaustive strategies may become computationally expensive as the  number of decision groups and options increases.

- Calculation errors terminate the affected calculation path.

- Minimum and maximum strategies prioritize successful results over failed results.

- Python receives the textual interpreter output rather than native Python calculation results.

- The Eff Bridge does not provide a security sandbox. Only trusted Eff source code should be executed.

### Resources

- <a href="https://www.eff-lang.org/"> Eff Programming Language </a>

- <a href="https://github.com/matijapretnar/eff"> Eff GitHub Repository </a>

- <a href="https://docs.python.org/3/library/subprocess.html"> Python subprocess documentation </a>

- <a href="https://docs.python.org/3/library/tempfile.html"> Python tempfile documentation </a>

- <a href="https://docs.python.org/3/library/pathlib.html"> Python pathlib documentation </a>