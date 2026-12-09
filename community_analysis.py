
import pandas as pd

# Load community detection results
nodes = pd.read_csv("output/community_detection_results.csv")

# Calculate community sizes
community_sizes = nodes.groupby("__glayCluster").size()

print("\nCOMMUNITY SIZES")
print(community_sizes)

# Calculate league composition of each community
composition = pd.crosstab(
    nodes["__glayCluster"],
    nodes["league"]
)

# Add total number of clubs per community
composition["Total"] = composition.sum(axis=1)

print("\nCOMMUNITY LEAGUE COMPOSITION")
print(composition.to_string())

# Display summary
print("\nTotal communities:", nodes["__glayCluster"].nunique())
print("Total clubs:", len(nodes))

# Validate results
assert len(nodes) == 132
assert nodes["__glayCluster"].notna().all()
assert nodes["__glayCluster"].nunique() == 4

print("Validation passed.")

# Save community summary
composition.to_csv("output/community_summary.csv")

print("\nCommunity summary saved successfully.")
