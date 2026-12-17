library(dplyr) #The R equivalent of Pandas
library(ggplot2) #The R equivalent of Matplotlib

FILENAME <- "growth_data.csv" #<- is the same as = in python
OUTPUT_PNG <- "growth_plot_R.png" #Need to add this to actually have an output graph

Groups <- c("Control", "Pesticide")
Size <- c(11, 7)
DPI <- 300

#COLOURS <-( #Forgot the c which allows multiple vectors
COLOURS <-c(
"Control" = "blue",
"Pesticide" = "green"
)

SHOW_DATA <- TRUE
INDIVIDUAL_ALPHA <- 0.15
ERROR_BAR_CAPSIZE <- 5

#def load_data(filename) - this is the python way not R
load_data <- function(filename) {
df <- read.csv(filename)  

required_columns <- c("group", "individual", "time", "length")
missing <- setdiff(required_columns, names (df)) #This took way too long to figure out 

if (length(missing) > 0) {
stop(paste("Missing columns:", missing))
} #R doesnt need indentations wooo!
#ds <- as.numeric(df("time", "length")) #not ds its df, also time and length need to be seperate 
#dftime <- as.numeric(df("time")) - Need to add a $ after df and remove the double brackets
df$time <- as.numeric(df$time)
df$length <- as.numeric(df$length)

#df <- arrange(df, "group", "individiaul", "time") - Don't need quotations if using the arrange function in R
df <- arrange(df, group, individual, time) #I need to learn to spell apparently
return(df)
}

calculate_summary <- function(df) {
#summary <- df % - turns out its %>% to order/summarise
summary <- df %>%
group_by(group, time) %>% #had to add the %>% again
summarise(
mean = mean(length, na.rm = TRUE),
sd = sd(length, na.rm = TRUE),
#n = sum(is.na(length)) - Doesnt work
n = sum(!is.na(length)) #The exclamation mark was needed 
)

#sqrt(summary) - The R functions for this are different
summary$sem <- summary$sd/sqrt(summary$n)
return(summary)
}

plot_growth <- function(df, summary) { #aes = determines visually represented data
p <- ggplot(data = summary, aes(x = time, y = mean, colour = group)) + #R calculates colour differently to python
geom_line() +
geom_point() +

geom_errorbar(
aes(ymin = mean - sem, ymax = mean + sem), #Rs version of xerr and yerr
width = 0.2
)

p <- p + geom_line(
data = df,
#aes(x = time, y = length,) need to leave this open and close later
aes(x = time, y = length,
group = interaction(group, individual),
colour = group),
alpha = 0.15
)

p <- p + scale_colour_manual(values = COLOURS)

p <- p + labs(
title = "Control vs Pesticides",
x = "Time (days)", #Forgot to put a comma here
y = "Length (mm)"
)

p <- p + theme_bw()

ggsave(
filename = "Growth_Output.png", 
plot = p,
width = Size[1],
height = Size[2],
dpi = DPI
)

print(p)
}

main <- function() {
df <- load_data(FILENAME)
print(nrow(df))
print(table(df$group))
summary <- calculate_summary(df)
print(summary)
plot_growth(df, summary)
}

main()
