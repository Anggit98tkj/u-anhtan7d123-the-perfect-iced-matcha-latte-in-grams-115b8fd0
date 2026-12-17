import os

ENTRY = """Perfect Iced Matcha Latte (1 glass)
4g ceremonial matcha
60g water
180g cold whole milk
10g honey
120g ice
1. Sift matcha into a bowl. Add water and whisk briskly in a zigzag for 20 seconds until smooth and lightly frothy.
2. Stir honey into milk, then pour over ice in a tall glass.
3. Slowly pour matcha over the back of a spoon onto the milk to layer it; stir before drinking.
Tip: Use 75°C water, not boiling, so the matcha stays sweet and never bitter."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
