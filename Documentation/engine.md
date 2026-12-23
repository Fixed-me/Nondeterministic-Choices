Contains the core implementation of the nondeterministic decision engine.

The engine separates mathematical operations, decision-making strategies and error handling through algebraic effects.

## Effects

| Effect           | Description |
| :---             | :---        | 
| Choose           | Requests an integer from a list of available options. |
| CalculationError | Signals a calculation error without directly defining how it should be handled. |

Choose - Requests an integer from a list of available options.

CalculationError - Signals a calculation error without directly defining how it should be handled.

## Data Types

calculation_result is an algebraic data type representing either a successful calculation or an error.

```eff
type calculation_result =
  | Success of int
  | Error of string
```

This allows successful results and error messages to be stored within the same typed list.

## Decision Handlers

| Handler       | Description |
| :---          | :---        |
| choose_first  | Selects the first option of each decision group |
| choose_last   | Selects the last option of each decision group |
| choose_all    | Evaluates all reachable calculation paths. |
| choose_max    | Returns the highest successful calculation result. |
| choose_min    | Returns the lowest successful calculation result. |
| choose_random | Randomly selects an option from each decision group.

## Core Functions

| Function       | Description |
| :---           | :---        |
| calculate      | Recursively processes an arbitrary number of decision groups using a provided mathematical operation. |
| compare_result | Compares calculation results while prioritizing successful results over errors. |
| nth            | Retrieves an element from a list by its index. |
| add            | Adds two integers. |
| substract      | Subtracts two integers. |
| multiply       | Multiplies two integers. |
| divide         | Divides two integers and signals a calculation error if the divisor is zero. |