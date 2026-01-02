# La Liga Fantasy Data Collection Plan

## Objective
Collect 3-4 seasons of player-level and team-level data for La Liga fantasy point prediction (2025-26 or 2026-27 season).

## Data Requirements

### Time Period
- **Historical Data**: 2022-23, 2023-24, 2024-25, 2025-26 seasons
- **Target Prediction**: 2026-27 season (or 2025-26 if current season is incomplete)

### Player Coverage
1. **Current La Liga Players** (2025-26 season)
   - All players in current La Liga squads
   - Full historical data from La Liga seasons

2. **Transfer Players** (Multi-League History)
   - Players who joined La Liga from other leagues
   - Historical data from their previous leagues:
     - Premier League
     - Bundesliga
     - Serie A
     - Ligue 1
     - Other European leagues (as needed)
   - Example: Bellingham (came from Bundesliga to La Liga)

3. **Youth Academy Players** (Future Implementation)
   - Players promoted from La Liga B teams
   - Segunda División statistics as proxy
   - *Note: Deprioritized for initial implementation*

### Data Categories

#### Player Performance Metrics
- Goals scored
- Assists
- xG (Expected Goals)
- xA (Expected Assists)
- Matches played / Minutes played
- Shots, Shots on target
- Key passes
- Successful dribbles
- Tackles, Interceptions
- Clean sheets (for defenders/goalkeepers)
- Goals conceded (for defenders/goalkeepers)
- Saves (for goalkeepers)

#### Fantasy-Specific Data
- **Historical Fantasy Points** (PRIMARY METRIC)
- Player prices/salaries per season
- Ownership percentages (if available)
- Position classification (GK, DEF, MID, FWD)

#### Team-Level Data
- Team performance by season
- League position/standings
- Goals scored/conceded per team
- Home/Away splits

#### Transfer & Career Data
- Transfer history (club, league, season)
- Age progression
- Injury history (if available)

## Data Sources Strategy

### Option 1: Official La Liga Fantasy Platform
- **Pros**: Official fantasy points, accurate pricing
- **Cons**: May not have historical API, limited to La Liga only
- **Use Case**: Primary source for La Liga fantasy points and current season data

### Option 2: FBref (Football Reference)
- **Pros**: Comprehensive stats across multiple leagues, free access, 5+ seasons historical data
- **Cons**: No direct fantasy points, requires web scraping
- **Use Case**: Primary source for player performance metrics across all leagues

### Option 3: Understat
- **Pros**: Excellent xG/xA data, free API
- **Cons**: Limited to top 5 leagues, recent seasons only
- **Use Case**: Supplement xG/xA data

### Option 4: Football-Data.org API
- **Pros**: Free tier available, structured JSON API
- **Cons**: Limited historical depth
- **Use Case**: Backup source for team-level data

### Option 5: SofaScore / API-Football (RapidAPI)
- **Pros**: Real-time data, comprehensive coverage
- **Cons**: Paid API, rate limits
- **Use Case**: Consider for production system (not required for one-time analysis)

### Recommended Approach
1. **FBref** (web scraping) - Multi-league player stats
2. **Official La Liga Fantasy** (web scraping/API if available) - Historical fantasy points
3. **Understat** (API) - xG/xA enrichment
4. **Manual CSV compilation** - As fallback for hard-to-access fantasy points

## Data Collection Workflow (Notebook-Based)

### Phase 1: Player Identification
**Notebook**: `01_player_identification.ipynb`
1. Scrape current La Liga squads (2025-26)
2. Build master player list with metadata (name, team, position, age)
3. Create player IDs/mapping for cross-league tracking

### Phase 2: Transfer History Mapping
**Notebook**: `02_transfer_history.ipynb`
1. For each player, trace transfer history back 3-4 seasons
2. Identify source league for each season
3. Build `player_season_league` mapping table
4. Output: `data/player_transfer_history.csv`

### Phase 3: Multi-League Data Collection
**Notebook**: `03_data_import.ipynb` (PRIMARY NOTEBOOK)
1. **La Liga Data**
   - Scrape FBref La Liga player stats (2022-23 to 2025-26)
   - Scrape historical fantasy points from La Liga Fantasy platform
   
2. **Other Leagues Data**
   - For transfer players, fetch stats from source leagues
   - Premier League, Bundesliga, Serie A, Ligue 1
   - Match player names/IDs across leagues
   
3. **xG/xA Enrichment**
   - Pull Understat data for all players
   - Merge with base dataset

### Phase 4: Data Processing & Merging
**Notebook**: `04_data_processing.ipynb`
1. Merge multi-league data into unified player histories
2. Handle edge cases:
   - Mid-season transfers (pro-rate stats)
   - Loan spells
   - Missing data (imputation strategies)
3. Calculate derived features:
   - Points per 90 minutes
   - Form indicators (last N games)
   - Consistency metrics (std dev of points)

### Phase 5: Data Validation & EDA
**Notebook**: `05_data_validation.ipynb`
1. Check data completeness
2. Identify anomalies/outliers
3. Generate summary statistics
4. Visualize distributions

## Data Storage Structure

```
data/
├── raw/                          # Raw scraped data (by source)
│   ├── fbref_laliga_2022_23.csv
│   ├── fbref_laliga_2023_24.csv
│   ├── fbref_premierleague_2022_23.csv
│   ├── laliga_fantasy_points_2022_23.csv
│   └── understat_xg_2022_23.csv
├── interim/                      # Intermediate processed data
│   ├── player_transfer_history.csv
│   └── player_season_league_mapping.csv
└── processed/                    # Final merged datasets
    ├── player_master.csv         # Player metadata
    ├── player_stats_all_seasons.csv   # Multi-league unified stats
    └── fantasy_points_historical.csv  # Fantasy points by season
```

## Technical Approach

### Semi-Automated Pipeline (Notebook-Based)
- **Philosophy**: One-time analysis, not production system
- **Execution**: Jupyter notebooks with manual checkpoints
- **Benefits**:
  - Interactive data exploration
  - Easy to debug and adjust
  - Visualize data quality issues in real-time
  - Can manually fix edge cases
  - No need for robust error handling/scheduling

### Key Libraries
```python
# Web scraping
import requests
from bs4 import BeautifulSoup
import selenium  # If needed for dynamic content

# Data processing
import pandas as pd
import numpy as np

# API clients
import understat  # For xG data

# Utilities
import time  # Rate limiting
import json
from datetime import datetime
```

### Rate Limiting & Ethics
- Implement polite scraping (1-2 second delays)
- Cache scraped data to avoid re-fetching
- Respect robots.txt
- Consider manual CSV compilation for small datasets

## Implementation Priority

### MVP (Minimum Viable Product)
1. Current La Liga players only
2. Last 2 seasons of data (2023-24, 2024-25)
3. Basic stats: goals, assists, fantasy points, minutes played
4. Single source: FBref + La Liga Fantasy manual data

### Full Implementation
1. All La Liga players (current season)
2. 3-4 seasons historical data
3. Multi-league transfer tracking
4. Comprehensive stats (xG, xA, defensive stats)
5. Multiple data sources merged

### Future Enhancements (Deprioritized)
- Youth academy players (Segunda División stats)
- Injury history tracking
- Real-time season data updates
- Advanced metrics (progressive passes, pressures, etc.)

## Next Steps

1. **Research Phase** (Week 1)
   - Test access to La Liga Fantasy historical data
   - Verify FBref scraping feasibility
   - Test Understat API

2. **Development Phase** (Week 2-3)
   - Build player identification notebook
   - Implement FBref scraper
   - Collect La Liga fantasy points (manual if needed)

3. **Integration Phase** (Week 4)
   - Merge multi-league data
   - Handle transfer players
   - Validate data quality

4. **Analysis Ready** (Week 5)
   - Clean, processed dataset ready for modeling
   - Documented assumptions and limitations

## Key Challenges & Mitigation

| Challenge | Mitigation Strategy |
|-----------|-------------------|
| Fantasy points not available via API | Manual CSV compilation from La Liga Fantasy website archives |
| Player name matching across leagues | Use multiple identifiers (name + age + position), manual verification |
| Mid-season transfers | Pro-rate stats, flag incomplete seasons |
| Youth players with no history | Skip for MVP, add later with Segunda División data |
| Rate limiting on scraping | Cache aggressively, implement delays, spread over multiple days |

## Success Criteria

- ✅ 100% coverage of current La Liga players
- ✅ 3 seasons minimum of historical data per player
- ✅ Historical fantasy points for 90%+ of players
- ✅ Transfer players tracked to source leagues
- ✅ < 5% missing data in key metrics (goals, assists, minutes)
- ✅ Data ready for machine learning model training
