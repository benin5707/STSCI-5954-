# Week 5 - Labeling and Supervised Learning
## Overview
Our objective this week was to 
- obtain lyrics from the list of failures from week 4
- apply sentiment analysis on the song lyrics to generate mood labels
- perform supervised learning with the generated mood labels
- draft a report outline 

## Data
### Newly Generated Datasets
- `geniusLyrics.jsonl` - Contains the `track_id`, `track_name`, `track_artist`, and lyrics of songs from `failed_lyrics.jsonl` that were successfully queried from the Genius API.
- `failedGenius.jsonl` - Contains the `track_id`, `track_name`, `track_artist`, error type, and error message for songs that could not be retrieved through the Genius API.

### Modifications to Existing Datasets
- `spotify_songs.csv` - added mood labels from sentiment analysis to prepare for supervised learning.

### Discarded Datasets
- `notWordy.csv` - songs from `failed_lyrics.jsonl` that had `speechiness` below the .33 threshold. Discarded as songs at .04 in `speechiness` had lyrics, indicating that the threshold was not suitable for identifying songs with lyrics.
- `extraSongs.csv`- songs that had `speechiness` above the .33 threshold. Discarded because lyrics existing for songs with speechiness values below the threshold indicated that speechiness alone was insufficient for determining whether a song contained lyrics.

## Methodology
- Built a filtering program (`filtersongs.py`) that assigned songs into one of two lists based on the 0.33 threshold for the speechiness audio feature. The threshold was largely unsuitable for deciding whether a song had lyrics.
- Queried the Genius API (`geniusLyrics.py`) using the lyricsgenius library to obtain lyrics for songs that we were unable to obtain lyrics for from LRCLIB. 
- Performed sentiment analysis on obtained lyrics utilizing two models from huggingface and BERT, respectively.

## Results

## Limitations and Obstacles
- Speechiness below 0.33 was likely to represent music and other non-speech tracks. However, there existed entries with speechiness at 0.04 that clearly had lyrics, so we had to scrap the two lists we produced. Refer to the failed attempt subfolder to view the results.
- Only 1373 of the missing 5231 song lyrics were successfully queried. Edits, remixes, and extended versions have different names which results in the API being unable to find the song. Additionally, artist names may also be listed differently such as The Black Eyed Peas, which on the Genius website is referred to as Black Eyed Peas. 
- Having two different sentiment analysis models may not have the same list of moods to label with, such as nostalgia or regret. Additionally, they may have different results depending on the training data. 
- Token length and how the sentiment analysis model processes the lyrics may result in bias. Words like hate may be cut off from the surrounding context by token length or the context may be ignored, resulting in a bias toward an angry mood.

## Deliverables
- **Preliminary Report Outline:**  Drafted section headers and one to two sentence summary of each section of final report.

## Next Steps
- Continue with supervised learning