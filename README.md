# La Liga Fantasy Team Optimizer

## Goal
Build a Python application that constructs the optimal La Liga Fantasy Team for an entire season.

## Approach
Step-by-step development: Start with data collection → optimization → frontend → AI integration

## Time Horizon
Optimize for the overall season (total points across 38 games), not week-by-week.

---

## Data Requirements

### Data Sources
Need to identify where to get the data (APIs or scraping)

### Data Details
- **Granularity**: Season-level aggregates (not match-by-match)
- **Historical Depth**: Past 3-4 seasons
- **Metrics Needed**:
  - Goals scored
  - Goals created
  - xG (Expected Goals)
  - Assists
  - Matches played
  - Fantasy points

### The Transfer Challenge
**Problem**: Players transferring into La Liga from other leagues (e.g., Premier League)

**Solution Needed**: 
- System must fetch their previous season's data from their old league
- Cannot treat new La Liga players as having "zero" past performance
- Example: If a player joins La Liga in 2024, fetch their 2023 data from Premier League

---

## Optimization Engine

### Goal
Select the "Best 11" players that maximize total projected points

### Constraints
- **Budget Cap**: Team must fit within salary cap (e.g., €100 Million)
- **Positions**: Must fulfill valid formation rules (e.g., 1 GK, 4 DEF, etc.)
- **League Rules**: Need to research La Liga Fantasy rules

### Method
Calculate optimal combination of players based on projected performance vs. cost

---

## AI & LLM Integration

### Purpose
Connect the final team/dashboard to an AI agent (LLM)

### Functionality
- **Natural Language Input**: Users can type commands to alter constraints
- **Example Commands**:
  - "I definitely want Lamine Yamal in my team"
  - "I want to play a 4-3-2-1 formation"
- **How It Works**: AI interprets text prompts and updates constraints in the backend to regenerate the optimal team

---

## Frontend

### Technology
Streamlit dashboard

### Output
- List/table of top 11 players
- Visualizations of the team (pitch view)
- Player stats and value display
- Interactive elements

---

## Development Process

### Mode
Guided, iterative coding - step-by-step with code snippets

### Starting Point
Begin with data ingestion and handling the multi-league data issue

### Final Goal
Deployed Streamlit app

### Workflow
Daily GitHub push/pull workflow
