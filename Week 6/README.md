# Week 6 - Labeling and Supervised Learning
## Overview
Our objective this week was to 
- apply sentiment analysis to finalize labels
- conduct supervised learning
- present our findings

## Data
### Modifications to Existing Datasets
- `spotify_songs.csv` - added activity labels based on playlist names to certain songs. Changed version is labeled `addActivities.csv` in the data archive.
- `addActivities.csv` - combined labels across duplicate `track_id` values, then combined across duplicate `track_artist` and `track_name` pairs. Duplicates were then retained depending on which genre and subgenre occured the most.
- `compressed_lyrics.parquet` - converted to a jsonl file for consistency `convertedLyrics.jsonl`

## Methodology
- Filtered through the `playlist_name` and categorized them by activities if applicable. Used the corresponding `playlist_id` and used a program (`activityLabels.R`) to write them to a csv (`addActivities.csv`)
- Propagated the new activity labels to duplicate `track_id` and combined into a list where applicable. Then propagated it to duplicates based on identical `track_name` and `track_artist`. Determined the genre that occurred the most for a given song and discarded extra duplicate rows. (`labelmergeclean.py`)


## Results

## Limitations and Obstacles


## Deliverables


## Next Steps
