#addition of labels was done in R as I had similar code already prepared
library(dplyr)
beginClean <- read.csv("spotify_songs.csv")



beginClean <- beginClean %>%
  mutate(
    Activity = case_when(
      
      #Driving label
      playlist_id %in% c(
        "37i9dQZF1DX6TIU4D13lOY", 
        "37i9dQZF1DWUFmyho2wkQU"
        ) ~ "Driving",
      
      #Working Out
      playlist_id %in% c(
        "4TG1lzMD9HFvZ9E1Bk6Gnu",
        "37i9dQZF1DX76t638V6CA8",
        "3YouF0u7waJnolytf9JCXf",
        "5nOO372uzpOM5rB2bRWfkp",
        "6kXNv8J3HCYztxjOIUzApv",
        "5nQrMpkyWmxPX0gk74htMk",
        "37i9dQZF1DWSJHnPb1f0X3",
        "5BqOZpVEqRDfZScvW1QUyA",
        "6KnQDwp0syvhfHOR4lWP7x"
      ) ~ "Working Out",
      
      #Working
      playlist_id %in% c(
      "37i9dQZF1DX1lwxXvReaux"
      ) ~ "Working",
      
      #Partying/Dancing
      playlist_id %in% c(
        "29jj7pQlDqnWclbHQk21Rq",
        "2yofeyPwe0ZNmJHTrGz2Qt",
        "0SqaMfNsngZCpPw0UuelA7",
        "4PjiT7SWnUsTTTvKOuR76f",
        "37i9dQZF1DX4RDXswvP6Mj",
        "37i9dQZF1DWUUPO0Sbx2CM",
        "6mMk6QCzEgT3QGaCV1R4S5",
        "73uj4YmsC7SJ6SbUMTvf07"
      ) ~ "Partying/Dancing",  
      
      TRUE ~ NA_character_
    )
  )

write.csv(
  beginClean,
  "addActivities.csv",
  row.names = FALSE
)
    