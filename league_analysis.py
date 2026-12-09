import pandas as pd

# Load network data
nodes = pd.read_csv("output/big_five_nodes.csv")
edges = pd.read_csv("output/big_five_edges.csv")

# Simplify league names
nodes["league"] = nodes["league"].replace({
    "1 Bundesliga": "Bundesliga",
    "Primera Division": "La Liga"
})

# Assign leagues to source and target clubs
league_map = nodes.set_index("club_id")["league"]

edges["source_league"] = edges["source"].map(league_map)
edges["target_league"] = edges["target"].map(league_map)

assert edges["source_league"].notna().all()
assert edges["target_league"].notna().all()

# League-to-league transfer matrix
matrix = pd.pivot_table(
    edges,
    values="weight",
    index="source_league",
    columns="target_league",
    aggfunc="sum",
    fill_value=0
)

print("\nLEAGUE TRANSFER MATRIX")
print(matrix.to_string())

# Incoming and outgoing transfers
summary = pd.DataFrame({
    "Incoming": matrix.sum(axis=0),
    "Outgoing": matrix.sum(axis=1)
})

summary["Total Activity"] = (
    summary["Incoming"] + summary["Outgoing"]
)

print("\nLEAGUE TRANSFER ACTIVITY")
print(summary.to_string())

# Internal and external transfers
internal = edges.loc[
    edges["source_league"] == edges["target_league"],
    "weight"
].sum()

external = edges.loc[
    edges["source_league"] != edges["target_league"],
    "weight"
].sum()

total = edges["weight"].sum()

print("\nWITHIN VS BETWEEN LEAGUES")
print(f"Within leagues: {internal} ({internal/total:.2%})")
print(f"Between leagues: {external} ({external/total:.2%})")
print("Total transfers:", total)

# Validate results
assert internal + external == total == 3642
assert matrix.to_numpy().sum() == total

print("Validation passed.")

# Save results
matrix.to_csv("output/league_transfer_matrix.csv")
summary.to_csv("output/league_transfer_summary.csv")

print("League analysis saved successfully.")

import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(10, 7))

im = ax.imshow(matrix.values, cmap="Blues")

ax.set_xticks(range(len(matrix.columns)))
ax.set_xticklabels(matrix.columns, rotation=30, ha="right")

ax.set_yticks(range(len(matrix.index)))
ax.set_yticklabels(matrix.index)

for i in range(len(matrix.index)):
    for j in range(len(matrix.columns)):
        value = matrix.iloc[i, j]
        ax.text(j, i, value, ha="center", va="center",
                color="white" if value > 400 else "black")

ax.set_title("League-to-League Football Transfers (2020–2024)")
ax.set_xlabel("Destination League")
ax.set_ylabel("Source League")

fig.colorbar(im, label="Number of Transfers")

plt.tight_layout()
plt.savefig("output/league_transfer_heatmap.png", dpi=300)
plt.show()