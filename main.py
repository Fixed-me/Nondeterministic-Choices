from desicion_engine import DecisionEngine

engine = DecisionEngine()

result = engine.calculate(
    operation="divide",
    strategy="all",
    options=[[1, 2], [1, 0]]
)

print(result.stdout)