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
- `convertedLyrics.jsonl` - dropped 932 null values which were being registered as floats during sentiment analysis (`cleanConverted.jsonl`).

## Methodology
- Filtered through the `playlist_name` and categorized them by activities if applicable. Used the corresponding `playlist_id` and used a program (`activityLabels.R`) to write them to a csv (`addActivities.csv`)
- Propagated the new activity labels to duplicate `track_id` and combined into a list where applicable. Then propagated it to duplicates based on identical `track_name` and `track_artist`. Determined the genre that occurred the most for a given song and discarded extra duplicate rows. (`labelmergeclean.py`)
- Performed sentiment analysis using the ModernBERT model (`ModernBERT_Lyrics_Emotion_Classification.ipynb`) after converting and cleaning the parquet file containing lyrics (`cleanConverted.jsonl`)
- Performed supervised learning in two batches, once with the activity labels and once with the mood labels


## Results

## Limitations and Obstacles
- Sentiment analysis using the ModernBert model was processing at a rate of approximately 1 song per minute. With 16,349 song lyrics to process, that would be roughly 11.33 days of non stop processing. Even splitting the songs among 4 people, would still require roughly 2.57 to generate all the labels

## Deliverables


## Next Steps
