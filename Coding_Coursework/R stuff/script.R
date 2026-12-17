#Q1
library(dplyr) #Loading the nescesary libraries for the analysis 
library(ggplot2)

filename <- "pumpkins.csv" #my data set (4)
pumpkins <- read.csv(filename)

head(pumpkins)
str(pumpkins)
#Q2
sorted_pumpkins <- pumpkins %>% #This section should dynamically sort and identify to the heaviest pumpkins
  arrange(desc(weight_lbs))
head(sorted_pumpkins, 1) #So far opens up a table in bash that organises the pumpkins
#Q3 
lbs_to_kg <- function(lbs) { #Wouldn't run forgot to define function
  return(lbs * 0.4536) #1 lbs to a kg
}
pumpkins$weight_kg <- lbs_to_kg(pumpkins$weight_lbs)
head(pumpkins$weight_kg) #Added to see if it actually works
#Q4
pumpkins$weight_class <- cut(
  pumpkins$weight_kg,
  breaks = c(-Inf, 100, 300, Inf),
  labels = c("light", "medium", "heavy"),
  right = FALSE #Entered false in lowercase so it did not run properly
)
table(pumpkins$weight_class) #This creates a table for output to ensure all the new variables are inputted and work properlu 
#Q5
scatter_plot <- ggplot(data = pumpkins,
  aes(x = est_weight, y = weight_lbs, colour = weight_class)) +  #Same concept as the conversion and some of the Qs to create a scatter
  geom_point(alpha = 0.4) + #Didn't add the + meaning R treated these as two seperate commands creating an incorrectly labled graph
  labs(title = "Estimated vs Actual Pumpkin Weight",
       x = "Estimated weight (lbs)",
       y = "Actual weight (lbs)",
       colour = "weight Class")
 ggsave("pumpkin_scatter.png", plot = scatter_plot) #Outputs the scatter plot can check if code correct
#Q6
countries <- c("United States", "United Kingdom", "Canada") #My 3 countries chosen to filter although the UK has a much smaller sample size so results may look skewed 

#filtered_pumpkins <- pumpkins - Filtering for the 3 chosen countries %>% carries on to the next line
filtered_pumpkins <- pumpkins %>%
  filter(country %in% countries)

#write.csv(filtered_pumpkins, "pumpkins_filtered.csv", rw.names = FALSE)
write.csv(filtered_pumpkins, "pumpkins_filtered.csv", row.names = FALSE)

table(filtered_pumpkins$country) #This creates the filtered table
#Q7
country_mean <- filtered_pumpkins %>%
  group_by(country) %>%
  #summarise(mean_weight = mean(weight_kg, na.rm = TRUE)) #Added na.rm = TRUE 
summarise(mean_weight = mean(weight_kg, na.rm = TRUE)) %>% #Once again forgot %>% so it didn't continue to the next line
#aarrange(desc(mean_weight))
arrange(desc(mean_weight))
#print(mean_weight) - not the variable name
print(country_mean)
#Q7B
variety_mean <- filtered_pumpkins %>% #Basically the exact same as above
  group_by(country, variety) %>%
summarise(mean_weight = mean(weight_kg, na.rm = TRUE)) %>% 
arrange(mean_weight) #removing desc allows for the code to sort from lowest to highest instead 
print(variety_mean, n = Inf) #Adding n = Inf displays all rows of the tibble/table rather than just the first 10
#Q8
box_plot <- ggplot(data = filtered_pumpkins,
#ggplot(aes(x = country, y = weight_kg), data = filtered_pumpkins)) + - put ggplot twice causing it to abort
aes(x = country, y = weight_kg)) +
  geom_boxplot() +
  labs(title = "Pumpkin Weight by Country",
x = "Country",
y = "Pumpkin Weight (kg)")

ggsave("pumpkin_boxplot.png", plot = box_plot)
#Q9
#facet_plot <- facet_plot + #Honestly had to google facet plot to jog memory
facet_plot <- box_plot +
  #facet_wrap(variety) +
  facet_wrap(~variety) +
  labs(title = "Pumpkin Weight by Country and Variety")

ggsave("pumpkin_facet.png", plot = facet_plot,
       width = 15, height = 12) #Bit of QA to get to what looks best 
