
import pandas as pd
from pathlib import Path


# --------------------------------------------------
# 1. Load and filter the original dataset
# --------------------------------------------------

df = pd.read_csv("data/original_dataset.csv")

# Keep transfers from 2020 through 2024 (inclusive)
filtered_df = df[df["year"].between(2020, 2024)].copy()


# --------------------------------------------------
# 2. Select transfers between Europe's Big Five leagues
# --------------------------------------------------

# Use the exact country and league names in the dataset
big_five = {
    ("England", "Premier League"),
    ("Spain", "Primera Division"),
    ("Germany", "1 Bundesliga"),
    ("Italy", "Serie A"),
    ("France", "Ligue 1")
}

# Identify transfers originating from Big Five clubs
source_mask = pd.Series(
    list(zip(
        filtered_df["source_country"],
        filtered_df["source_league"]
    )),
    index=filtered_df.index
).isin(big_five)

# Identify transfers going to Big Five clubs
target_mask = pd.Series(
    list(zip(
        filtered_df["target_country"],
        filtered_df["target_league"]
    )),
    index=filtered_df.index
).isin(big_five)

# Both clubs must belong to one of the Big Five leagues
big_five_df = filtered_df[source_mask & target_mask].copy()


# --------------------------------------------------
# 3. Create the node table
# --------------------------------------------------

# Extract club information from the source side
source_nodes = big_five_df[
    ["source_club_id", "source_club", "source_country", "source_league"]
].copy()

source_nodes.columns = [
    "club_id", "club_name", "country", "league"
]

# Extract club information from the target side
target_nodes = big_five_df[
    ["target_club_id", "target_club", "target_country", "target_league"]
].copy()

target_nodes.columns = [
    "club_id", "club_name", "country", "league"
]

# Combine both tables and retain one record per club
nodes_df = pd.concat(
    [source_nodes, target_nodes],
    ignore_index=True
).drop_duplicates(subset=["club_id"])


# --------------------------------------------------
# 4. Create the directed edge table
# --------------------------------------------------

# Group transfers by selling and receiving club
# Weight represents the number of transfers between them
edges_df = (
    big_five_df
    .groupby(["source_club_id", "target_club_id"])
    .size()
    .reset_index(name="weight")
)

edges_df.columns = ["source", "target", "weight"]


# --------------------------------------------------
# 5. Validate the network
# --------------------------------------------------

node_ids = set(nodes_df["club_id"].astype(str))

missing_sources = set(edges_df["source"].astype(str)) - node_ids
missing_targets = set(edges_df["target"].astype(str)) - node_ids

duplicate_nodes = nodes_df["club_id"].duplicated().sum()

duplicate_edges = edges_df.duplicated(
    subset=["source", "target"]
).sum()

total_transfers = edges_df["weight"].sum()

print("\nNETWORK VALIDATION")
print("------------------------------")
print("Missing source IDs:", len(missing_sources))
print("Missing target IDs:", len(missing_targets))
print("Duplicate node IDs:", duplicate_nodes)
print("Duplicate directed edges:", duplicate_edges)

# Stop the script if any structural validation fails
assert not missing_sources, "Some source clubs are missing from the node table."
assert not missing_targets, "Some target clubs are missing from the node table."
assert duplicate_nodes == 0, "Duplicate club IDs found."
assert duplicate_edges == 0, "Duplicate directed edges found."
assert total_transfers == len(big_five_df), "Transfer counts do not match."


# --------------------------------------------------
# 6. Export the CSV files for Cytoscape
# --------------------------------------------------

# Create the output folder 
output_dir = Path("output")
output_dir.mkdir(exist_ok=True)

nodes_df.to_csv(output_dir / "big_five_nodes.csv", index=False)
edges_df.to_csv(output_dir / "big_five_edges.csv", index=False)


# --------------------------------------------------
# 7. Display the final network summary
# --------------------------------------------------

print("\nFINAL NETWORK")
print("------------------------------")
print("Nodes:", len(nodes_df))
print("Directed edges:", len(edges_df))
print("Total transfers:", total_transfers)

print("\nFiles saved successfully:")
print(output_dir / "big_five_nodes.csv")
print(output_dir / "big_five_edges.csv")
