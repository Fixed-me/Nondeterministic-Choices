Provides a generic interface between Python and the Eff interpreter.

This module is independent of the decision engine and can be used to execute other Eff programs.

Class: **Eff**

| Method | arguments | Description |
| :---   | :---        | :---      | 
| run_file() | path = "The path to the file as a string", options= "Your input you give your eff file (not needed) | Executes an existing Eff source file. | 
| run_code() | code = "The code you wanna execute as a string", options = options= "Your input you give your eff file (not needed) | Executes Eff source code provided as a Python string. |