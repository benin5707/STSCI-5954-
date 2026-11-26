import pandas as pd

beginClean = pd.read_csv("Data/addActivities.csv")

#Step 1 - share activity tags with duplicate track_ids
#define a merging function
def mergeLabels(labelList):
    validLabels = labelList.dropna().unique() #drop NaN values, and only keep 1 entry of each
    return sorted(validLabels) if len(validLabels) > 0 else None

#create a mapping
activityLabels = beginClean.groupby('track_id')['Activity'].agg(mergeLabels)
#mapping merged labels by activity
beginClean['Activity'] = beginClean['track_id'].map(activityLabels)

#Step 2 - check same artist and song name and share activity tags again
#I need a new function because merging lists causes an error
def mergeLabelsv2(labelList):
    uniqueValues = set()
    for labels in labelList.dropna(): #remove NA values
        if type(labels) == list: #if we made a list in first set 
            uniqueValues.update(labels)
        else:
            uniqueValues.add(labels)
    return sorted(uniqueValues) if len(uniqueValues) > 0 else None
#needed sorted to convert it to a list 

activityLabels2 = beginClean.groupby(
    ['track_artist', 'track_name']
    )['Activity'].agg(mergeLabelsv2)
#note can't use .map cause that only takes single columns
#also need a drop to prevent 2 columns
beginClean = beginClean.drop(columns = ['Activity']).merge(
    activityLabels2, 
    on = ['track_artist', 'track_name'],
    how = 'left'
    )

#Step 3 - Check for same genre across duplicates - if there exist drop the ones that are different
#Group songs 
cleanedSongs = []
GroupSongs = beginClean.groupby(
    ['track_artist', 'track_name'],
    group_keys = False
    )
#group keys allows me to apply later 
#For loop - go over each pair and check for genre matches across different ids
for (artist, track), group in GroupSongs:
    #count number of instances matching a genre with different track_ids
    #Note: This doesn't account for 3 raps in 1 duplicate track_id - but the goal
    #is to prevent different genres for feature comparison with the same song
    tracksPerGenre = group.groupby('playlist_genre')['track_id'].transform('nunique')
    tracksPerSubgenre = group.groupby('playlist_subgenre')['track_id'].transform('nunique')

    #add these two then start comparing
    group['totalCount'] = tracksPerGenre + tracksPerSubgenre

    #reorder then drop according
    group = group.sort_values(
        by = ['totalCount'],
        ascending = False
        )
    #now tracks are ordered with the highest genre count first we can drop
    cleanedSongs.append(
        group.drop(
            columns = ['totalCount']
            )#not useful anymore
        .drop_duplicates(
            subset = ['track_id'],
            keep = "first") #first entry should be shared genre otherwise it doesn't matter
        )

#finished for loop, now need to recombine and write it to a file
finalClean = pd.concat(cleanedSongs, ignore_index = True)
finalClean.to_csv("Data/dupeActivities.csv", index = False)