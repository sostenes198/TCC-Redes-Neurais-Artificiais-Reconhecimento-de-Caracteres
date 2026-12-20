"""Bar chart of the validation rates reported in the article. No model is retrained."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parents[1] / "docs" / "assets"
out.mkdir(parents=True, exist_ok=True)

examples = ["10 per vowel", "20 per vowel", "30 per vowel"]
mean_rule = [46, 39, 66]
sqrt_rule = [70, 44, 33]

fig, ax = plt.subplots(figsize=(8.2, 4.2))
x = range(len(examples))
width = 0.36
ax.bar([i - width / 2 for i in x], mean_rule, width, label="100-50-1 (mean rule)", color="#4C72B0")
ax.bar([i + width / 2 for i in x], sqrt_rule, width, label="100-10-1 (square-root rule)", color="#C44E52")
ax.set_ylabel("Validation accuracy (%)")
ax.set_xticks(list(x), examples)
ax.set_ylim(0, 100)
ax.set_title("Vowel recognition — validation accuracy reported in the article")
ax.legend(frameon=False)
fig.tight_layout()
fig.savefig(out / "validation-accuracy.png", dpi=140)
print(out / "validation-accuracy.png")
