# Football Transfer Network Analysis (2020–2024)

## Project Overview

This project investigates player transfer relationships between football clubs across Europe's top five leagues from 2020 to 2024 using complex network analysis.

The objective is to identify highly connected clubs, examine transfer activity, detect communities, and understand structural patterns within the European football transfer market.

## Research Question

How are football clubs in Europe's top five leagues connected through player transfers between 2020 and 2024, and what structural patterns emerge from these relationships?

## Dataset and License

The dataset was obtained from the Football Transfers Dataset (2005–2024), created by Tiago Cumetti and published on Zenodo.

Dataset: https://zenodo.org/records/17921143

License: Creative Commons Attribution 4.0 International (CC BY 4.0)

The original dataset was filtered to include player transfers between clubs in Europe's top five leagues from 2020 to 2024. Transfer records were then aggregated into directed and weighted edges for network analysis.

The analysis focuses on:

Premier League (England)

La Liga (Spain)

Bundesliga (Germany)

Serie A (Italy)

Ligue 1 (France)

The original dataset is not included in this repository. Only processed data, analysis scripts, results and visualizations are provided.

## Network Overview

| Metric | Value |
|---|---:|
| Time period | 2020–2024 |
| Transfer records | 3,642 |
| Nodes (football clubs) | 132 |
| Directed edges | 2,396 |
| Network type | Directed and weighted |

Each node represents a football club, while each directed edge represents a transfer relationship between two clubs. Edge weights represent the number of transfers in that direction.

## Tools and Technologies

- Python
- Pandas
- Matplotlib
- Cytoscape
- clusterMaker2 (GLay)
- Visual Studio Code

## Network Analysis

The following analyses were conducted:

- Degree analysis
- Weighted degree analysis
- Betweenness centrality
- Clustering coefficient
- Degree distribution
- Community detection
- League-level comparison

## Key Findings

- Chelsea recorded the highest degree with 85 incident directed edges.
- Atalanta BC recorded the highest weighted degree with 164 incoming and outgoing transfers combined.
- Community detection using GLay identified four communities.
- Serie A recorded the highest number of within-league transfers (838).
- Approximately 56.7% of transfers occurred within leagues, while 43.3% occurred between leagues.

## Visualizations

### Degree Distribution

![Degree Distribution](degree%20distribution.png)

### Community Detection

![Community Detection](community_detection.png)

### League-Level Transfer Comparison

![League Transfer Heatmap](output/league_transfer_heatmap.png)

## Project Structure

- `prepare_network.py` — Data preparation and network construction.
- `weighted_degree.py` — Weighted degree analysis.
- `community_analysis.py` — Community composition analysis.
- `league_analysis.py` — League-level transfer analysis.
- `football_transfer_network.cys` — Cytoscape network session.
- `output/` — Processed data and analysis results.

## Authors

- Princewill Ilomechine
- Charunya Krishnamurthy

## Academic Context

CSCI 4430 — Complex Networks

Saint Mary's University, Halifax, Canada.

## Data Availability

The original dataset is available through the Zenodo link provided above and is not included in this repository.

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/princewill67/Football-Transfer-Network.git
cd Football-Transfer-Network
```

### 2. Install the required Python libraries

```bash
python -m pip install -r requirements.txt
```

### 3. Download the dataset

Download the original dataset from:
https://zenodo.org/records/17921143

Create a `data` folder and save the dataset as:

`data/original_dataset.csv`

### 4. Prepare the network

```bash
python prepare_network.py
```

### 5. Run the weighted degree analysis

```bash
python weighted_degree.py
```

### 6. Perform community detection

Open the network in Cytoscape and use the GLay algorithm available through the clusterMaker2 app.

Export the node table, including the GLay community assignments, as:

`output/community_detection_results.csv`

Then run:

```bash
python community_analysis.py
```

### 7. Run the league-level analysis

```bash
python league_analysis.py
```

### 8. Explore the network

Open `football_transfer_network.cys` in Cytoscape to explore the network and its visualizations.
