
import pandas as pd

# Load the network data
nodes = pd.read_csv("output/big_five_nodes.csv")
edges = pd.read_csv("output/big_five_edges.csv")

# Calculate weighted in-degree and out-degree
weighted_in = edges.groupby("target")["weight"].sum()
weighted_out = edges.groupby("source")["weight"].sum()

# Assign weighted degree values to each club
nodes["weighted_in_degree"] = (
    nodes["club_id"].map(weighted_in).fillna(0).astype(int)
)

nodes["weighted_out_degree"] = (
    nodes["club_id"].map(weighted_out).fillna(0).astype(int)
)

# Calculate total weighted degree
nodes["weighted_degree"] = (
    nodes["weighted_in_degree"] + nodes["weighted_out_degree"]
)

# Display the top five clubs by weighted in-degree
print("\nTOP 5 CLUBS BY WEIGHTED IN-DEGREE")
print(nodes.nlargest(5, "weighted_in_degree")[
    ["club_name", "weighted_in_degree"]
].to_string(index=False))

# Display the top five clubs by weighted out-degree
print("\nTOP 5 CLUBS BY WEIGHTED OUT-DEGREE")
print(nodes.nlargest(5, "weighted_out_degree")[
    ["club_name", "weighted_out_degree"]
].to_string(index=False))

# Display the top five clubs by total weighted degree
print("\nTOP 5 CLUBS BY TOTAL WEIGHTED DEGREE")
print(nodes.nlargest(5, "weighted_degree")[
    ["club_name", "weighted_degree"]
].to_string(index=False))

# Validate the results
total_transfers = edges["weight"].sum()

assert nodes["weighted_in_degree"].sum() == total_transfers
assert nodes["weighted_out_degree"].sum() == total_transfers

print("\nTotal transfers:", total_transfers)
print("Validation passed.")

# Save the results
nodes.to_csv("output/weighted_degree_results.csv", index=False)

print("\nWeighted degree results saved successfully.")
