Eff is a functional programming language based on algebraic effects and their handlers

github: "https://github.com/matijapretnar/eff"

to start and be able to execute code:

1. OPAM Compiler einrichten
2. "opam pin add -k git eff https://github.com/matijapretnar/eff.git" in terminal
3. "eval $(opam env)" # to run the eff comp for only this one instance
4. the interpreter is started by just typing "eff" into the terminal
5. to start a file just type "eff filename.eff"

Specific for this "Engine" for int Lists

For easier handling just go in main.py and paste an operation, an strategie and an your int List as options.

What operations and strategies there are is shown in "Dcoumentation" under "main.md"

The "eff_bridge.py" is an wrapper that is standalone for execute, more under "Ducomentation/eff_brige.md"


This is the work of round about 3-4 weeks of writing and trying to understand the code and the syntax